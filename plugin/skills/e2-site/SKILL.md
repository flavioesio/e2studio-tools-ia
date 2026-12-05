---
name: e2-site
description: >
  This skill should be used when the user says "abre o site do manual", "mostra o manual", "gera o site",
  "muda o layout", "muda as cores do site", "reestrutura o site", "nova seção no site", or wants to view,
  regenerate or redesign the E2Studio IA manual website.
metadata:
  version: "0.3.1"
---

# Site do manual

Respond in Portuguese. The site is generated: `site/template.html` (layout) + `data/catalog.json` (content) → `scripts/build.py` → `docs/index.html`. Never edit `docs/index.html` by hand.

## Just view it

- Read-only viewing can use the plugin's own copy: `manual/docs/index.html` works offline in any browser.
- If the session can publish pages, publish that file as a page and give the user the link.

## Change layout or visual

1. Work in the repository working copy (see `../e2-adicionar/references/copia-de-trabalho.md`).
2. Load a design skill before touching the layout: `frontend-design` (preferred). If the UI Craft rules are available, follow its redesign → critique → polish steps; never run its hooks or CLI without approval.
3. Keep the approved identity unless the user asks otherwise:
   - light background (white), black and signal red `#E10A1F`; no gold;
   - logo: black E2 block with red dot + wordmark "E2Studio" + "Tools" in red + red "IA" badge (`docs/assets/marca/logo-e2studio-ia.svg`);
   - tags with red gradient border; font Archivo;
   - Início with Objetivos (rows), Profissões (pills), Tipos de ferramenta (list); simple, little text.
4. Show changes as a preview first and wait for approval before replacing the official site.
5. Screenshot at desktop (1280–1440 px) and mobile (375–390 px) and check for errors before showing.
6. After approval: `/e2-publicar` (minor version bump).

## New section or page

Add the data to `catalog.json` (with validation in `scripts/build.py`), render it in `site/template.html`, link it in the navigation and in the Início, then follow steps 4–6.
