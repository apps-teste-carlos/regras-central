"""Testa checagens/senhas.toml: o que tem de reprovar e o que tem de passar. Todos os valores são inventados.

Uso: python3 checagens/testar_senhas.py <caminho do gitleaks>
"""
import pathlib
import subprocess
import sys
import tempfile

REPROVA = [
    ("a.html", 'const password = "admin123";'),
    ("a.js", "let senha='1234';"),
    ("a.js", 'if (senha === "gato2024") ok();'),
    ("a.json", '{"password": "Verao2026!"}'),
    ("a.js", 'const senhaAdmin = "abacaxi";'),
    ("a.html", '<input type="password" value="admin123">'),
    ("a.html", '<input value="admin123" id="x" type="password">'),
    (".env", "DB_PASSWORD=batata"),
    ("a.yml", "  password: batata9"),
    ("a.ts", 'const senha: string = "abacaxi";'),
    ("a.py", 'SENHA_BANCO = "abacaxi"'),
    ("a.js", 'if (campo.password !== "abacaxi") sair();'),
    ("a.java", 'String apiKey = "abacate1";'),
    ("a.js", 'config["password"] = "abacaxi";'),
]
PASSA = [
    ("a.html", '<label>Senha <input id="senha" name="password" type="password" autocomplete="current-password" required></label>'),
    ("a.js", 'const senha = document.getElementById("senha").value;'),
    ("a.js", "const password = process.env.DB_PASSWORD;"),
    ("a.json", '{"password": "Senha", "token": "Digite o token recebido"}'),
    (".env", "DB_PASSWORD="),
    ("a.yml", "  password: ${DB_PASSWORD}"),
    ("a.js", 'form.append("password", valor); const tipoToken = "Bearer";'),
    ("a.js", 'const erroSenha = "Senha incorreta, tente de novo";'),
    ("a.jsx", '<input type="password" value={senha} placeholder="Sua senha" />'),
    ("a.css", 'input[type="password"] { color: "#fff"; }'),
    ("a.yml", "  id-token: write"),
    ("a.js", 'const passwordUrl = "/conta/senha";'),
]

gitleaks = str(pathlib.Path(sys.argv[1]).resolve())
regras = str(pathlib.Path(__file__).with_name("senhas.toml").resolve())
erros = 0
for esperado, casos in ((1, REPROVA), (0, PASSA)):
    # "\r\n" é o fim de linha do Windows: a regra tem de valer para os dois.
    for nome, texto, fim in [(n, t, f) for n, t in casos for f in ("\n", "\r\n")]:
        with tempfile.TemporaryDirectory() as pasta:
            pathlib.Path(pasta, nome).write_bytes((texto + fim).encode())
            saida = subprocess.run([gitleaks, "dir", pasta, "--config", regras, "--redact", "--no-banner"],
                                   capture_output=True, text=True)
        # 0 = nada encontrado, 1 = senha encontrada ou erro: confere também o texto, para um erro não passar por acerto.
        achou = "leaks found:" in saida.stderr
        if saida.returncode != esperado or achou != bool(esperado):
            erros += 1
            print(f"ERRADO (devia {'reprovar' if esperado else 'passar'}): {nome} (fim de linha {fim!r}): {texto}\n{saida.stderr}")
total = 2 * (len(REPROVA) + len(PASSA))
print(f"{total - erros} de {total} casos certos.")
sys.exit(1 if erros else 0)
