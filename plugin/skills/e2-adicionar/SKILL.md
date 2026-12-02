---
name: e2-adicionar
description: >
  This skill should be used when the user sends a new URL (GitHub repository, Instagram/TikTok/Facebook reel,
  YouTube video, site or post) and says "adiciona ao manual", "inclui no e2studio", "analisa esse e atualiza o manual",
  "novo recurso", "olha essa ferramenta", or shares files/skills to include. It incorporates the resource into the
  E2Studio IA catalog, restructures workflows, professions and site, and publishes a new version.
metadata:
  version: "0.3.0"
---

# Adicionar recurso ao manual

Respond in Portuguese. The full procedure (how to read reels, extract video frames, find the official repo, the ficha schema, categories, empregos) is in the manual's `CLAUDE.md` — read it first. This skill is the checklist that wraps it.

## 1. Prepare the working copy

Follow `references/copia-de-trabalho.md`: find or clone the `flavioesio/e2studio-tools-ia` repository, `git pull`, confirm it is clean. Never edit the installed plugin's files.

## 2. Analyze the URL

Apply the manual's `CLAUDE.md` section "Quando o usuário mandar uma URL nova":
- next source ID = highest `R<n>` in `fontes` + 1;
- GitHub → `python scripts/add_repo.py dono/repo --cat <categoria> --area <área> --fonte R<n> --write`;
- reel/video → caption first, then video frames; then find each tool's official repository;
- site/post → read it and confirm on the official site.
Search for real before discarding anything (frames, GitHub search, web). Not found → `descartados` with what was searched.

For shared files with no public URL (a skill folder, a zip), package them in `docs/assets/downloads/<id>.zip` and fill `download` in the ficha.

## 3. Restructure the whole scenario

- New or better tool for a workflow step → swap it in as `principal` and keep the old one in `alternativas`.
- Add the tool to the right `empregos` (`nucleo` or `extras`) with a one-line `papel`; resolve a `lacuna` if it now has an answer.
- New goal not covered → propose a new workflow (ask before creating it).
- Update `status` of tools that changed.

## 4. Validate and publish

1. `python scripts/build.py` (fix any validation error).
2. Look at the generated site (screenshot or open `docs/index.html`) to confirm the new item shows correctly.
3. Run `/e2-publicar` with the message `Adiciona R<n>: <resumo>`: commit + push to GitHub, publish the site and generate the new `.plugin`.

## 5. Report

A few lines: what entered (tool, category, stars, cost), what changed in workflows and professions, what was discarded and why, and that the new plugin file is ready to install.
