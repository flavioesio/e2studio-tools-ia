"""Monta o plugin e2studio-ia a partir do repositório.

Uso:
    python scripts/empacotar_plugin.py                 # usa a versão de e2studio.json
    python scripts/empacotar_plugin.py --versao 0.2.0  # grava a versão nova e empacota

Resultado: dist/e2studio-ia-<versao>.plugin (zip com .claude-plugin/, skills/, README.md e manual/).
Só biblioteca padrão.
"""
import argparse
import json
import re
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN_SRC = ROOT / "plugin"
DIST = ROOT / "dist"
# o que vai para dentro de manual/
MANUAL_ITENS = ["CLAUDE.md", "README.md", "e2studio.json", "data", "scripts", "site", "docs"]
IGNORAR = {"__pycache__", ".DS_Store", ".git", "dist", ".pytest_cache"}
# o upload de plugins recusa zip dentro de zip: os downloads das skills ficam só no repositório e no site publicado
EXTENSOES_FORA = {".zip", ".plugin", ".skill"}


def gravar_versao(v):
    cfg_p = ROOT / "e2studio.json"
    cfg = json.loads(cfg_p.read_text(encoding="utf-8"))
    cfg["versao_plugin"] = v
    cfg_p.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    pj_p = PLUGIN_SRC / ".claude-plugin" / "plugin.json"
    pj = json.loads(pj_p.read_text(encoding="utf-8"))
    pj["version"] = v
    pj_p.write_text(json.dumps(pj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for sk in (PLUGIN_SRC / "skills").glob("*/SKILL.md"):
        t = sk.read_text(encoding="utf-8")
        t = re.sub(r'(\n  version: )"[^"]*"', rf'\1"{v}"', t, count=1)
        sk.write_text(t, encoding="utf-8")


def validar():
    pj = json.loads((PLUGIN_SRC / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", pj["name"]), "nome do plugin precisa ser kebab-case"
    assert re.fullmatch(r"\d+\.\d+\.\d+", pj["version"]), "versão precisa ser X.Y.Z"
    skills = list((PLUGIN_SRC / "skills").glob("*/SKILL.md"))
    assert skills, "nenhuma skill encontrada"
    for sk in skills:
        t = sk.read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---\n", t, re.S)
        assert m, f"{sk}: falta o cabeçalho YAML"
        assert re.search(rf"^name: {sk.parent.name}$", m.group(1), re.M), f"{sk}: name diferente da pasta"
        assert "description:" in m.group(1), f"{sk}: falta description"
        desc = m.group(1).split("description:", 1)[1].split("\nmetadata:", 1)[0].lstrip(" >\n")
        assert not re.search(r"[<>]", desc), f"{sk}: a description não pode ter < ou > (o upload lê como tag XML)"
    return pj, skills


def copiar(src, dst):
    if src.is_dir():
        shutil.copytree(src, dst, ignore=lambda d, names: [n for n in names if n in IGNORAR or Path(n).suffix.lower() in EXTENSOES_FORA])
    else:
        shutil.copy2(src, dst)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--versao")
    a = ap.parse_args()
    if a.versao:
        gravar_versao(a.versao)
    pj, skills = validar()
    v = pj["version"]
    stage = DIST / "e2studio-ia"
    if stage.exists():
        shutil.rmtree(stage)
    stage.mkdir(parents=True)
    for item in (".claude-plugin", "skills", "README.md"):
        copiar(PLUGIN_SRC / item, stage / item)
    (stage / "manual").mkdir()
    for item in MANUAL_ITENS:
        if (ROOT / item).exists():
            copiar(ROOT / item, stage / "manual" / item)
    nested = [f for f in stage.rglob("*") if f.is_file() and f.suffix.lower() in EXTENSOES_FORA]
    assert not nested, f"arquivos compactados dentro do plugin: {nested[:3]}"
    out = DIST / f"e2studio-ia-{v}.plugin"
    if out.exists():
        out.unlink()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(stage.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(stage).as_posix())
    n = sum(1 for _ in stage.rglob("*") if _.is_file())
    print(f"ok: {out.relative_to(ROOT)} · versão {v} · {len(skills)} skills · {n} arquivos · {out.stat().st_size/1e6:.1f} MB")


if __name__ == "__main__":
    main()
