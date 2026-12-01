#!/usr/bin/env python3
"""Atualiza estrelas, forks, licença e datas de cada repositório do catálogo.

Usa a API do GitHub. Com a variável GITHUB_TOKEN definida (a GitHub Action já
define), o limite é alto; sem token, são 60 consultas por hora.

Uso:  python scripts/update_github_stats.py
"""
import json
import os
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "catalog.json"


def get(repo):
    req = urllib.request.Request(f"https://api.github.com/repos/{repo}",
                                 headers={"Accept": "application/vnd.github+json"})
    tok = os.environ.get("GITHUB_TOKEN")
    if tok:
        req.add_header("Authorization", f"Bearer {tok}")
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def main():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    today = date.today().isoformat()
    changed = 0
    for t in d["ferramentas"]:
        g = t.get("github")
        if not g or not g.get("repo"):
            continue
        try:
            r = get(g["repo"])
        except Exception as e:  # repositório renomeado, removido ou limite atingido
            print(f"! {g['repo']}: {e}")
            continue
        if r.get("full_name") and r["full_name"] != g["repo"]:
            print(f"~ {g['repo']} agora é {r['full_name']}")
            g["repo"] = r["full_name"]
            g["url"] = r["html_url"]
        new = {
            "stars": r.get("stargazers_count"),
            "forks": r.get("forks_count"),
            "updated": (r.get("pushed_at") or "")[:10] or g.get("updated"),
            "created": (r.get("created_at") or "")[:10] or g.get("created"),
            "owner": r["owner"]["login"],
            "owner_url": r["owner"]["html_url"],
            "owner_type": r["owner"]["type"],
            "homepage": r.get("homepage") or g.get("homepage"),
            "archived": r.get("archived", False),
        }
        lic = (r.get("license") or {}).get("spdx_id")
        if lic and lic != "NOASSERTION":
            new["license"] = lic
        if any(g.get(k) != v for k, v in new.items()):
            changed += 1
        g.update(new)
        g["checked"] = today
    d["atualizado"] = today
    DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"ok: {changed} repositórios com dados novos")


if __name__ == "__main__":
    main()
