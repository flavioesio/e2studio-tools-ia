---
name: e2-proposta
description: >
  This skill should be used when the user describes a client request or a job ("cliente quer", "orçamento para",
  "proposta para", "quanto cobrar por", "monta uma proposta", "briefing do cliente") and needs it turned into a
  proposal for E2Studio IA: scope, deliverables, tool stack from the manual, costs, timeline and next steps.
metadata:
  version: "0.3.1"
---

# Proposta para cliente

Respond in Portuguese. Use the manual data in `manual/data/catalog.json` (plugin root, two levels above this skill).

## 1. Understand the request

Extract from what the user said: client and industry, deliverable(s), quantity and frequency, deadline, budget (if any), channels, and whether the client appears on camera. Ask at most 3 short questions for what is missing and essential (use multiple-choice questions when available). If the user is away, assume and state the assumptions.

## 2. Map to the manual

- Pick the matching profession in `empregos` and workflow(s) in `workflows`.
- Build the stack: one tool per step (`principal`), free/local first, with cost, stars and whether it is already installed.
- Flag anything that spends credits or needs a paid plan, with the approximate monthly cost written as "a confirmar no site oficial" unless the catalog has the value.

## 3. Write the proposal

Sections, short:
1. **Objetivo do cliente** — one paragraph.
2. **Entregas** — list with quantity and format (e.g., 8 Reels 9:16 por mês, até 45 s).
3. **Como vamos produzir** — the workflow steps and tools (table: etapa, ferramenta, custo).
4. **Prazo** — per delivery and first delivery date.
5. **Investimento** — the studio's fee is the user's decision: leave a field to fill or use the value the user gave; list tool costs separately.
6. **O que precisamos do cliente** — materials, approvals, access.
7. **Próximos passos** — including `/e2-novo-projeto <ID>` to set up the production.

Deliver it as a document the user can edit and send (use the session's document output when available). Never send anything to the client yourself.
