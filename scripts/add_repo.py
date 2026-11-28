#!/usr/bin/env python3
"""Rascunho de ficha a partir de um repositório do GitHub.

Busca estrelas, forks, licença, datas e dono, baixa até 2 imagens do README
para docs/assets/img/ e imprime a ficha em JSON para revisar e colar em
data/catalog.json (ou use --write para inserir direto).

Uso:
  python scripts/add_repo.py dono/repo --cat skill --area B --fonte R16 [--write]
"""
import argparse
import io
import json
import os
import re
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "catalog.json"
IMG = ROOT / "docs" / "assets" / "img"
SKIP = ("shields.io", "badge", "star-history", "contrib.rocks", "visitor", "komarev", "sponsor", ".svg")


def fetch(url, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": "manual-ferramentas"})
    tok = os.environ.get("GITHUB_TOKEN")
    if tok and "api.github.com" in url:
        req.add_header("Authorization", f"Bearer {tok}")
    with urllib.request.urlopen(req, timeout=20) as r:
        data = r.read()
    return data if binary else data.decode("utf-8", "ignore")


def readme_images(full, branch):
    for name in ("README.md", "readme.md"):
        try:
            txt = fetch(f"https://raw.githubusercontent.com/{full}/{branch}/{name}")
            break
        except Exception:
            txt = None
    if not txt:
        return []
    base = f"https://raw.githubusercontent.com/{full}/{branch}/"
    found = re.findall(r"!\[[^\]]*\]\(([^)\s]+)", txt) + re.findall(r"<img[^>]+src=[\"']([^\"']+)", txt)
    out = []
    for u in found:
        if any(s in u.lower() for s in SKIP):
            continue
        u = u if u.startswith("http") else base + u.lstrip("./")
        u = u.split("#")[0]
        if u not in out:
            out.append(u)
    return out


def save_images(full, urls, limit=2):
    try:
        from PIL import Image
    except ImportError:
        return urls[:limit]  # sem Pillow: usa as URLs remotas
    IMG.mkdir(parents=True, exist_ok=True)
    slug = full.split("/")[1].lower()
    saved = []
    for u in urls:
        if len(saved) >= limit:
            break
        try:
            im = Image.open(io.BytesIO(fetch(u, binary=True)))
            im.seek(0)
            im = im.convert("RGB")
            if im.width < 200:
                continue
            im.thumbnail((960, 960))
            p = IMG / f"{slug}-{len(saved)+1}.jpg"
            im.save(p, quality=82)
            saved.append(f"assets/img/{p.name}")
        except Exception:
            continue
    return saved


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("--cat", default="skill", help="skill | plugin | conector | agente | modelo | motor | aplicativo | infra")
    ap.add_argument("--area", default="B", help="área de uso: chave em data/catalog.json -> areas (A–M)")
    ap.add_argument("--fonte", default="")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    r = json.loads(fetch(f"https://api.github.com/repos/{a.repo}"))
    full = r["full_name"]
    lic = (r.get("license") or {}).get("spdx_id")
    imgs = save_images(full, readme_images(full, r.get("default_branch", "main")))
    entry = {
        "id": full.split("/")[1].lower(),
        "nome": full.split("/")[1],
        "categoria": a.cat,
        "area": a.area,
        "descricao": f"REVISAR: {r.get('description') or ''}",
        "custo": "Grátis",
        "custo_detalhe": lic or "Licença não declarada",
        "onde_roda": "Claude Code",
        "status": "Novo",
        "confianca": "Verificado",
        "fontes": [a.fonte] if a.fonte else [],
        "workflows": [],
        "github": {
            "repo": full, "url": r["html_url"], "stars": r["stargazers_count"], "forks": r["forks_count"],
            "license": lic, "updated": (r.get("pushed_at") or "")[:10], "created": (r.get("created_at") or "")[:10],
            "owner": r["owner"]["login"], "owner_url": r["owner"]["html_url"], "owner_type": r["owner"]["type"],
            "homepage": r.get("homepage"), "checked": date.today().isoformat(),
        },
        "site": r.get("homepage") or None,
        "criador": {"nome": r["owner"]["login"], "url": r["owner"]["html_url"]},
        "instalar": None,
        "imagens": imgs,
        "tags": r.get("topics", [])[:5],
    }
    if a.write:
        d = json.loads(DATA.read_text(encoding="utf-8"))
        if any(t["id"] == entry["id"] or (t.get("github") or {}).get("repo") == full for t in d["ferramentas"]):
            print("Já existe no catálogo; não inseri.")
        else:
            d["ferramentas"].append(entry)
            DATA.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
            print("Inserido em data/catalog.json — revise a descrição (marcada com REVISAR).")
    print(json.dumps(entry, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
