---
name: e2-publicar
description: >
  This skill should be used when the user says "publica", "gera nova versão", "atualiza o plugin",
  "manda pro github", "gera o plugin de novo", "atualiza o e2studio", or right after any change to the
  E2Studio IA manual (new URL, layout change, review fixes). It works from any session: syncs with GitHub,
  rebuilds the site, commits and pushes, publishes the site and delivers a new e2studio-ia .plugin file.
metadata:
  version: "0.2.0"
---

# Publicar nova versão

Respond in Portuguese. Folders and rules: `../e2-adicionar/references/copia-de-trabalho.md` (read it first). GitHub `flavioesio/e2studio-tools-ia` is the source of truth; the Mac project folder is `~/Documents/esio-estudio-ia/e2studio-tools-ia`.

## 1. Find and sync the working copy

Follow "Onde trabalhar": current folder → Mac project folder → clone in the session. Then `git pull`. If the user asked only to "atualizar o plugin" and nothing changed locally, still pull: the newest commit on GitHub may be ahead of the installed plugin.

## 2. Version

Read `e2studio.json` → `versao_plugin` and compare with the installed plugin's version (`manual/e2studio.json` inside the installed plugin, if visible). Bump:
- patch for new URLs, data fixes, stars;
- minor for new workflows, professions, commands or layout.
If there are no changes and the installed version already equals `versao_plugin`, say "já está na versão mais recente" and stop.

## 3. Build and package

1. `python scripts/build.py` → must end with `ok:`.
2. `python scripts/empacotar_plugin.py --versao <nova>` → writes `dist/e2studio-ia-<versao>.plugin`. It refuses zip files inside the plugin and `<` or `>` in skill descriptions (the upload rejects both).

## 4. Commit and push

`git add -A && git commit -m "<mensagem> (v<versao>)"` then `git push` (in a shallow clone: `git -c push.negotiate=true push`). Never force-push.

## 5. Deliver

- Send the `.plugin` file in the conversation.
- Make sure a copy is in the Mac project folder `~/Documents/esio-estudio-ia/e2studio-tools-ia/dist/`: already there if you worked on the Mac; from a cloud session, write it there with the computer connection (ask for folder access once if needed). If the computer is not reachable, say so and keep only the chat copy.
- If the session can publish pages, republish `docs/index.html` to the manual's existing page.

## 6. Install

Plugins update only by upload: tell the user to upload the new file in Claude → Plugins → Upload (it replaces the previous version). In Claude Code, `/plugin` with the same file.

## Report

New version, what changed, commit link, where the `.plugin` was saved, and whether the Mac folder needs `git pull`.
