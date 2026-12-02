#!/usr/bin/env python3
"""Gera o site (docs/index.html) e o README.md a partir de data/catalog.json.

Uso:  python scripts/build.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "catalog.json"
TEMPLATE = ROOT / "site" / "template.html"
OUT_HTML = ROOT / "docs" / "index.html"
OUT_README = ROOT / "README.md"


def validate(d):
    ids = [t["id"] for t in d["ferramentas"]]
    dup = {i for i in ids if ids.count(i) > 1}
    assert not dup, f"IDs repetidos: {dup}"
    idset, fontes, wfs = set(ids), {f["id"] for f in d["fontes"]}, {w["id"] for w in d["workflows"]}
    for t in d["ferramentas"]:
        assert t["categoria"] in d["categorias"], f"{t['id']}: categoria {t['categoria']} não existe"
        assert t["area"] in d["areas"], f"{t['id']}: área {t['area']} não existe"
        for f in t["fontes"]:
            assert f in fontes or f == "Já tinha", f"{t['id']}: fonte {f} não existe"
        for w in t["workflows"]:
            assert w in wfs, f"{t['id']}: workflow {w} não existe"
        if t.get("download"):
            assert (ROOT / "docs" / t["download"]["arquivo"]).exists(), f"{t['id']}: download {t['download']['arquivo']} não encontrado"
        assert (t.get("github") or {}).get("url") or t.get("site") or t.get("download"), f"{t['id']}: sem URL e sem arquivo para baixar"
        for img in t["imagens"]:
            if not img.startswith("http"):
                assert (ROOT / "docs" / img).exists(), f"{t['id']}: imagem {img} não encontrada"
    for k, e in d.get("empregos", {}).items():
        for x in e["nucleo"] + e["extras"]:
            assert x["id"] in idset, f"emprego {k}: ferramenta {x['id']} não existe"
        for w in e["workflows"]:
            assert w in wfs, f"emprego {k}: workflow {w} não existe"
    for w in d["workflows"]:
        assert w["grupo"] in d["grupos"], f"{w['id']}: grupo {w['grupo']} não existe"
        for f in w["ferramentas"]:
            assert f in idset, f"{w['id']}: ferramenta {f} não existe"
        for e in w["etapas"]:
            for f in ([e["principal"]] if e["principal"] else []) + e["alternativas"]:
                assert f in idset, f"{w['id']}/{e['id']}: ferramenta {f} não existe"
        for q in w["perguntas"]:
            for o in q.get("opcoes", []):
                for et, f in (o.get("escolhe") or {}).items():
                    assert f is None or f in idset, f"{w['id']}/{q['id']}: ferramenta {f} não existe"


def fmt_stars(n):
    if n is None:
        return "—"
    return f"{n/1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def readme(d):
    L = []
    L.append("# E2Studio IA — Ferramentas & Workflows\n")
    L.append(f"Catálogo vivo de ferramentas, skills e modelos de IA para os projetos do estúdio. "
             f"**{len(d['ferramentas'])} ferramentas · {len(d['workflows'])} workflows · "
             f"{len(d['fontes'])} URLs analisadas** · atualizado em {d['atualizado']}.\n")
    L.append("**Navegar:** abra `docs/index.html` no navegador (funciona offline) ou publique `docs/` no GitHub Pages.\n")
    L.append("**Atualizar:** cole uma URL no Claude e escreva \"adiciona ao manual\". Veja `CLAUDE.md`.\n")
    L.append("## Começar um projeto (um comando)\n")
    L.append("```bash\npython scripts/novo_projeto.py            # pergunta o objetivo\npython scripts/novo_projeto.py --workflow W2\n```")
    L.append("Com o plugin **e2studio-ia** instalado: `/e2-novo-projeto` (ou `/e2-novo-projeto W2`). Todos os comandos: `/e2-guia`.\n")
    byid = {t["id"]: t for t in d["ferramentas"]}
    if d.get("empregos"):
        L.append("## Ferramentas por emprego\n")
        L.append(d.get("empregos_intro", "") + "\n")
        for k, e in d["empregos"].items():
            L.append(f"### {e['nome']}\n")
            L.append(f"{e['porque']}\n")
            L.append(f"**Rotina:** {e['rotina']}  \n**Workflows:** {', '.join(e['workflows'])}  \n**Primeiro passo:** {e['primeiro_passo']}\n")
            L.append("| Kit | Ferramenta | Papel |\n|---|---|---|")
            for tag, lst in (("Essencial", e["nucleo"]), ("Para ir além", e["extras"])):
                for x in lst:
                    L.append(f"| {tag} | {byid[x['id']]['nome']} | {x['papel']} |")
            if e.get("lacuna"):
                L.append(f"\n> Falta: {e['lacuna']}")
            L.append("")
        L.append("## Workflows por objetivo\n")
    for gk, g in d["grupos"].items():
        ws = [w for w in d["workflows"] if w["grupo"] == gk]
        if not ws:
            continue
        L.append(f"### {g['nome']}\n")
        for w in ws:
            rec = " ★ recomendado" if w.get("recomendado") else ""
            L.append(f"**{w['id']} — {w['nome']}**{rec} · {w['custo']} · setup {w['setup']}  ")
            L.append(f"{w['resultado']}  ")
            if w.get('quando'):
                L.append(f"_{w['quando']}_\n")
            else:
                L.append('')
            L.append("| Etapa | Recomendado | Alternativas |")
            L.append("| --- | --- | --- |")
            for e in w["etapas"]:
                pri = byid[e["principal"]]["nome"] if e["principal"] else ("opcional" if e["alternativas"] else e["nota"])
                alts = ", ".join(byid[x]["nome"] for x in e["alternativas"] if x != e["principal"])
                L.append(f"| {e['etapa']} | {pri} | {alts or '—'} |")
            L.append(f"\nComeçar: `python scripts/novo_projeto.py --workflow {w['id']}`\n")
    for k, c in d["categorias"].items():
        items = [t for t in d["ferramentas"] if t["categoria"] == k]
        if not items:
            continue
        items.sort(key=lambda t: -((t.get("github") or {}).get("stars") or 0))
        L.append(f"## {c['nome']}\n")
        L.append(f"{c['desc']}\n")
        L.append("| Ferramenta | Área de uso | Custo | ★ | Atualizado | Status | Descrição |")
        L.append("| --- | --- | --- | --- | --- | --- | --- |")
        for t in items:
            g = t.get("github") or {}
            name = f"[{t['nome']}]({g['url']})" if g.get("url") else (f"[{t['nome']}]({t['site']})" if t.get("site") else (f"{t['nome']} ([⬇ baixar](docs/{t['download']['arquivo']}))" if t.get("download") else t["nome"]))
            L.append(f"| {name} | {d['areas'][t['area']]['nome']} | {t['custo']} | {fmt_stars(g.get('stars'))} | {g.get('updated') or '—'} | {t['status']} | {t['descricao']} |")
        L.append("")
    L.append("## Fontes analisadas\n")
    L.append("| ID | Data | Autor | Link | O que trouxe |")
    L.append("| --- | --- | --- | --- | --- |")
    for f in reversed(d["fontes"]):
        L.append(f"| {f['id']} | {f['data']} | {f['autor']} | [{f['plataforma']}]({f['url']}) | {f['resumo']} |")
    L.append("\n---\nGerado por `scripts/build.py` a partir de `data/catalog.json`. Não edite este arquivo à mão.\n")
    return "\n".join(L)


def main():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    validate(d)
    payload = json.dumps(d, ensure_ascii=False).replace("</", "<\\/")
    icons = (ROOT / "site" / "icons.json").read_text(encoding="utf-8")
    html = TEMPLATE.read_text(encoding="utf-8").replace("__CATALOG__", payload).replace("__ICONS__", icons)
    OUT_HTML.parent.mkdir(parents=True, exist_ok=True)
    OUT_HTML.write_text(html, encoding="utf-8")
    OUT_README.write_text(readme(d), encoding="utf-8")
    print(f"ok: {len(d['ferramentas'])} ferramentas → {OUT_HTML.relative_to(ROOT)} e README.md")


if __name__ == "__main__":
    main()
