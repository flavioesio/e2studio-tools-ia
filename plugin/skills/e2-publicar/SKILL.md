---
name: e2-publicar
description: >
  This skill should be used when the user says "publica", "gera nova versão", "atualiza o plugin",
  "manda pro github", "gera o plugin de novo", or right after any change to the E2Studio IA manual
  (new URL, layout change, review fixes). It rebuilds the site, commits and pushes to GitHub,
  publishes the site preview and packages a new e2studio-ia .plugin file.
metadata:
  version: "0.1.1"
---

# Publicar nova versão

Respond in Portuguese. Work in the repository working copy (see `../e2-adicionar/references/copia-de-trabalho.md`), never in the installed plugin.

## Steps

1. **Version.** Read `e2studio.json` → `versao_plugin`. Bump it:
   - patch (0.1.0 → 0.1.1) for new URLs, data fixes and stars;
   - minor (0.1.x → 0.2.0) for new workflows, new professions, new commands or layout changes.
2. **Build.** `python scripts/build.py` — must end with `ok:`. Fix validation errors before continuing.
3. **Package.** `python scripts/empacotar_plugin.py --versao <nova>` — updates the version in `plugin/.claude-plugin/plugin.json` and in every skill's metadata, copies the manual into the plugin and writes `dist/e2studio-ia-<versao>.plugin`.
4. **Commit and push.** `git add -A && git commit -m "<mensagem> (v<versao>)"` and `git push`. If `repositorio` is empty in `e2studio.json`, follow the "Repositório ainda não existe" steps first. Never force-push.
5. **Site.** If the session can publish pages (artifact tool), republish `docs/index.html` to the manual's existing page; otherwise tell the user to open `docs/index.html` or the GitHub Pages URL.
6. **Deliver.** Send the `.plugin` file to the user (file-sending tool) so they can install the new version. Do not send the `dist/` folder.

## Report

One short block: new version number, what changed, commit link (if pushed), and "instale o arquivo e2studio-ia-<versao>.plugin para atualizar".
