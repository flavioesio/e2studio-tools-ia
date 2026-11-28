---
name: e2-revisar
description: >
  This skill should be used when the user says "revisa o manual", "confere o catálogo", "atualiza as estrelas",
  "tem link quebrado?", "o que está desatualizado", "faz uma auditoria", "verifica a segurança das skills",
  or periodically to keep the E2Studio IA manual accurate.
metadata:
  version: "0.1.0"
---

# Revisar o manual

Respond in Portuguese. Work in the repository working copy (see `../e2-adicionar/references/copia-de-trabalho.md`).

## Checks (run all, report in one table)

| Check | How |
|---|---|
| Estrelas e datas | `python scripts/update_github_stats.py` (needs `GITHUB_TOKEN`; without it, query the GitHub API through a browser tab on github.com, max 60 calls/hour) |
| Repositórios parados | `github.updated` older than 6 months → mark "Avaliar" and suggest an active alternative from the catalog |
| Links | Every `github.url`, `site`, `criador.url` and `fontes[].url` must answer; list the broken ones |
| Segurança | For third-party skills/plugins with status Novo/Avaliar: `skillspector scan <repo-url> --no-llm`; record HIGH/CRITICAL findings and what they mean |
| Lacunas | List `lacuna` fields in `workflows` and `empregos`; suggest what kind of tool would fill each |
| Duplicados | Tools with the same repository or very similar descriptions |
| Downloads | Every `download.arquivo` exists in `docs/assets/downloads/` |
| Validação | `python scripts/build.py` ends with `ok:` |

## After the checks

1. Show the table with what passed, what failed and the proposed fix for each item.
2. Apply only the fixes the user approves (data fixes can be grouped in one approval).
3. Then `/e2-publicar` with the message `Revisão: <resumo>` (patch version).

Never remove a tool on your own; propose moving it to `descartados` with the reason.
