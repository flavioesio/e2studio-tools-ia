---
name: e2-consultar
description: >
  This skill should be used when the user asks "qual ferramenta usar para", "qual a melhor skill para",
  "o que tem no manual para", "me aconselha", "compara X e Y", "qual o kit de marketing/fashion/arquitetura",
  "tem alguma ferramenta grátis para", "qual workflow para", or wants advice on AI tools, skills, models or
  workflows for a goal, a client or a profession using the E2Studio IA manual.
metadata:
  version: "0.3.1"
---

# Consultar e aconselhar

Answer from the manual, in Portuguese, short and direct. Data: `manual/data/catalog.json` in the plugin root (two levels above this skill). Rules: `manual/CLAUDE.md` ("Regras de escolha").

## Steps

1. Load `catalog.json`. Use `ferramentas`, `workflows`, `grupos`, `empregos`, `categorias`, `areas`.
2. Identify the kind of question:
   - **Objetivo** ("quero fazer X") → find the best `workflow` (match `grupo`, `nome`, `para`, `quando`) and list its `etapas` with the `principal` tool.
   - **Profissão** ("sou da área Y") → use `empregos[<chave>]`: `nucleo` (kit essencial with `papel`), `extras`, `workflows`, `primeiro_passo`, `lacuna`.
   - **Ferramenta específica** → show the tool's ficha: what it does, `custo`, `status`, `github.stars`, `onde_roda`, `instalacao`, `skills_destaque`.
   - **Comparação** → a table with one column per tool and rows: o que faz, custo, estrelas, última atualização, onde roda, já instalado?, quando escolher.
3. Recommend one option first, then at most two alternatives. Order by: already installed → free/local → more stars and recent activity → paid.
4. State cost plainly. Mark paid options and anything that spends credits as "pede aprovação".
5. If nothing in the manual fits, say so in one line, point the `lacuna` if any, and offer `/e2-adicionar` for a URL the user may have.
6. Close with the next action: `/e2-novo-projeto <ID>` for a workflow, or the install command for a single tool (after SkillSpector for third-party skills).

## Format

- Lead with the recommendation in one sentence.
- Use a small table only for comparisons or a kit.
- Link the original repository (`github.url`) or `site` for every tool named.
- Never invent tools; only recommend what is in the catalog unless the user asks to search outside it.
