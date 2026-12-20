# regras-central

Regras que valem para todos os apps. Só a equipe dev altera este repositório.

| Arquivo | O que é | Como chega aos projetos |
|---|---|---|
| `diretrizes/AGENTS.md` | Regras que a IA segue ao programar | Copiado para cada projeto |
| `diretrizes/CLAUDE.md` | Faz o Claude Code ler o `AGENTS.md` | Copiado para cada projeto |
| `diretrizes/versoes.json` | Versões oficiais das diretrizes e datas de bloqueio | Lido pela checagem |
| `.github/workflows/checagens.yml` | Checagens automáticas | Os projetos apontam para ele; vale na próxima checagem |
| `checagens/` | Scripts usados pelas checagens | Lido pela checagem |

Uma mudança na `main` afeta todos os projetos. Teste antes.

## Como publicar uma nova versão das diretrizes

1. Altere `diretrizes/AGENTS.md`.
2. Acrescente uma entrada no fim de `diretrizes/versoes.json`, com:
   - `versao`: o número seguinte;
   - `publicada`: a data de hoje (AAAA-MM-DD);
   - `sha256`: a impressão digital do arquivo. Se não souber calcular, abra o pull request assim mesmo: a checagem `validar` mostra o valor certo;
   - `bloquear_antigas_em`: a partir dessa data, projetos com versões anteriores são bloqueados. Para bloquear na hora, use a data de hoje.
3. Copie o `AGENTS.md` novo também para o `template-app`, para os projetos novos já nascerem atualizados.

Até a data de bloqueio, os projetos desatualizados só recebem um aviso.
