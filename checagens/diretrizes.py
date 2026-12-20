#!/usr/bin/env python3
"""Confere as diretrizes da IA contra as versões oficiais do regras-central.

Uso:
  diretrizes.py projeto <pasta-do-central> <pasta-do-projeto>
      Compara o AGENTS.md e o CLAUDE.md do projeto com os oficiais.
  diretrizes.py central <pasta-do-central>
      Confere se o versoes.json do próprio regras-central está correto.

Os arquivos do projeto são tratados só como dados: nada deles é executado.
"""
import datetime as dt
import hashlib
import json
import os
import re
import sys
from pathlib import Path

# Horário de Brasília (o Brasil não tem horário de verão desde 2019).
FUSO = dt.timezone(dt.timedelta(hours=-3))
LINK_OFICIAL = os.environ.get(
    "LINK_OFICIAL",
    "https://raw.githubusercontent.com/apps-teste-carlos/regras-central/main/diretrizes/AGENTS.md",
)

falhou = False
resumo = []


def ler(caminho: Path) -> bytes:
    # Windows grava fim de linha como \r\n; o conteúdo é o mesmo.
    return caminho.read_bytes().replace(b"\r\n", b"\n")


def impressao(conteudo: bytes) -> str:
    return hashlib.sha256(conteudo).hexdigest()


def data_br(d: dt.date) -> str:
    return d.strftime("%d/%m/%Y")


def hoje() -> dt.date:
    teste = os.environ.get("HOJE_TESTE")  # só para testes
    return dt.date.fromisoformat(teste) if teste else dt.datetime.now(FUSO).date()


def ok(texto):
    print(texto)
    resumo.append(f"✅ {texto}")


def aviso(titulo, texto):
    print(f"::warning title={titulo}::{texto}")
    resumo.append(f"⚠️ **{titulo}**: {texto}")


def erro(titulo, texto):
    global falhou
    falhou = True
    print(f"::error title={titulo}::{texto}")
    resumo.append(f"❌ **{titulo}**: {texto}")


def carregar_versoes(central: Path):
    """Lê e valida o versoes.json. Devolve a lista ou None se estiver inválido."""
    try:
        versoes = json.loads((central / "diretrizes/versoes.json").read_text(encoding="utf-8"))["versoes"]
    except Exception as e:  # noqa: BLE001
        erro("versoes.json inválido", f"não foi possível ler o arquivo: {e}")
        return None

    problemas = []
    if not versoes:
        problemas.append("a lista de versões está vazia")
    for i, v in enumerate(versoes, 1):
        if v.get("versao") != i:
            problemas.append(f"a {i}ª entrada deveria ter versao={i}")
        if not re.fullmatch(r"[0-9a-f]{64}", str(v.get("sha256", ""))):
            problemas.append(f"versão {i}: sha256 inválido")
        try:
            v["_publicada"] = dt.date.fromisoformat(v["publicada"])
        except Exception:  # noqa: BLE001
            problemas.append(f"versão {i}: data 'publicada' inválida (use AAAA-MM-DD)")
            continue
        bloquear = v.get("bloquear_antigas_em")
        if i == 1:
            v["_bloquear"] = None
            continue
        try:
            v["_bloquear"] = dt.date.fromisoformat(bloquear)
        except Exception:  # noqa: BLE001
            problemas.append(f"versão {i}: 'bloquear_antigas_em' inválida (use AAAA-MM-DD; para bloqueio imediato, a data de publicação)")
            continue
        if v["_bloquear"] < v["_publicada"]:
            problemas.append(f"versão {i}: o bloqueio não pode ser antes da publicação")
    if len({v.get("sha256") for v in versoes}) != len(versoes):
        problemas.append("há duas versões com o mesmo conteúdo")

    for p in problemas:
        erro("versoes.json inválido", p)
    return None if problemas else versoes


def data_de_bloqueio(versoes, indice):
    """Uma versão antiga é bloqueada na data mais cedo entre as versões publicadas depois dela."""
    return min(v["_bloquear"] for v in versoes[indice + 1:])


def checar_projeto(central: Path, projeto: Path):
    versoes = carregar_versoes(central)
    if versoes is None:
        erro("Erro da equipe dev", "as versões oficiais estão com problema. Avise a equipe dev.")
        return

    agents = projeto / "AGENTS.md"
    if not agents.is_file():
        erro("Diretrizes ausentes", f"o arquivo AGENTS.md não existe. Copie a versão oficial: {LINK_OFICIAL}")
    else:
        h = impressao(ler(agents))
        indice = next((i for i, v in enumerate(versoes) if v["sha256"] == h), None)
        atual = len(versoes)
        if indice is None:
            erro(
                "Diretrizes alteradas",
                "o AGENTS.md é diferente de todas as versões oficiais. As diretrizes são mantidas pela equipe dev "
                f"e não podem ser alteradas no projeto. Substitua pelo arquivo oficial, sem mudanças: {LINK_OFICIAL}",
            )
        elif indice == atual - 1:
            ok(f"Diretrizes na versão atual ({atual}).")
        else:
            limite = data_de_bloqueio(versoes, indice)
            sua = indice + 1
            if hoje() >= limite:
                erro(
                    "Diretrizes desatualizadas",
                    f"este projeto está na versão {sua}, e a atual é a {atual}. O prazo para atualizar terminou em "
                    f"{data_br(limite - dt.timedelta(days=1))}. Substitua o AGENTS.md pelo oficial, sem mudanças: {LINK_OFICIAL}",
                )
            else:
                aviso(
                    "Diretrizes desatualizadas",
                    f"este projeto está na versão {sua}, e a atual é a {atual}. A partir de {data_br(limite)} os pedidos "
                    f"serão bloqueados. Substitua o AGENTS.md pelo oficial, sem mudanças: {LINK_OFICIAL}",
                )

    claude = projeto / "CLAUDE.md"
    esperado = ler(central / "diretrizes/CLAUDE.md")
    if not claude.is_file() or ler(claude) != esperado:
        erro("CLAUDE.md alterado", "o CLAUDE.md deve conter só a linha '@AGENTS.md'. Ele é mantido pela equipe dev.")
    else:
        ok("CLAUDE.md correto.")


def checar_central(central: Path):
    versoes = carregar_versoes(central)
    if versoes is None:
        return
    h = impressao(ler(central / "diretrizes/AGENTS.md"))
    if versoes[-1]["sha256"] != h:
        erro(
            "Versão não registrada",
            f"o diretrizes/AGENTS.md mudou, mas a última versão do versoes.json não corresponde a ele. "
            f"Registre uma nova versão com sha256 {h}.",
        )
    else:
        ok(f"versoes.json correto. Versão atual: {len(versoes)}.")


def main():
    modo = sys.argv[1] if len(sys.argv) > 1 else ""
    if modo == "projeto" and len(sys.argv) == 4:
        checar_projeto(Path(sys.argv[2]), Path(sys.argv[3]))
    elif modo == "central" and len(sys.argv) == 3:
        checar_central(Path(sys.argv[2]))
    else:
        print(__doc__)
        sys.exit(2)

    destino = os.environ.get("GITHUB_STEP_SUMMARY")
    if destino:
        with open(destino, "a", encoding="utf-8") as f:
            f.write("### Diretrizes da IA\n\n" + "\n\n".join(resumo) + "\n")
    sys.exit(1 if falhou else 0)


if __name__ == "__main__":
    main()
