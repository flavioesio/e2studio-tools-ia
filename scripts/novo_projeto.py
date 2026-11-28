#!/usr/bin/env python3
"""Monta um projeto novo a partir de um workflow do manual, com um comando só.

    python scripts/novo_projeto.py                  # pergunta tudo
    python scripts/novo_projeto.py --workflow W2    # já escolhe o workflow
    python scripts/novo_projeto.py --listar         # mostra os workflows

O que ele faz:
  1. pergunta o objetivo e as escolhas do workflow (Enter aceita a sugestão);
  2. confere o que já existe no computador (Python, Node, Git, uv, Claude Code, FFmpeg);
  3. mostra o plano de instalação e instala passo a passo, sempre pedindo confirmação,
     passando o SkillSpector em cada skill/plugin de terceiros antes;
  4. cria a pasta do projeto com CLAUDE.md, PASSO-A-PASSO.md, marca.md e o primeiro prompt.

Opções:
  --pasta DIR        onde criar o projeto (padrão: pasta atual)
  --respostas ARQ    JSON com as respostas (pula as perguntas; usado pelo /novo-projeto)
  --sim              aceita todas as sugestões
  --so-guia          cria o projeto e o guia, mas não instala nada
  --dry-run          mostra os comandos sem executar
Só usa a biblioteca padrão do Python 3.8+.
"""
import argparse
import datetime
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data" / "catalog.json").read_text(encoding="utf-8"))
TOOLS = {t["id"]: t for t in DATA["ferramentas"]}
WFS = {w["id"]: w for w in DATA["workflows"]}

# ---------- terminal
COLOR = sys.stdout.isatty() and os.environ.get("NO_COLOR") is None
if os.name == "nt":
    os.system("")  # ativa cores ANSI no Windows 10+
def c(txt, code):
    return f"\033[{code}m{txt}\033[0m" if COLOR else txt
GOLD, DIM, OK, BAD, B = "33", "2", "32", "31", "1"

def titulo(txt):
    print("\n" + c("━" * 64, GOLD) + "\n" + c(" " + txt, B) + "\n" + c("━" * 64, GOLD))

def perguntar(texto, padrao=None, auto=False):
    if auto:
        print(f"{texto} {c('→ ' + str(padrao), DIM)}")
        return padrao
    sug = f" [{padrao}]" if padrao not in (None, "") else ""
    try:
        r = input(f"{texto}{c(sug, DIM)}: ").strip()
    except EOFError:
        r = ""
    return r or padrao

def escolher(texto, opcoes, padrao=None, auto=False):
    """opcoes: lista de (valor, rótulo). Retorna valor."""
    print(c(texto, B))
    idx_pad = 1
    for i, (v, rot) in enumerate(opcoes, 1):
        mark = ""
        if v == padrao:
            idx_pad, mark = i, c("  (sugerido)", GOLD)
        print(f"  {i}. {rot}{mark}")
    while True:
        r = perguntar("  Número", idx_pad, auto)
        try:
            return opcoes[int(r) - 1][0]
        except (ValueError, IndexError):
            print(c("  Digite um dos números da lista.", BAD))

def confirmar(texto, padrao=True, auto=False):
    r = perguntar(f"{texto} ({'S/n' if padrao else 's/N'})", "", auto and True)
    if auto:
        return padrao
    if not r:
        return padrao
    return r.lower().startswith("s") or r.lower().startswith("y")

# ---------- sistema
SO = {"Windows": "windows", "Darwin": "mac"}.get(platform.system(), "linux")
PY = "python" if os.name == "nt" else ("python3" if shutil.which("python3") else "python")
WHICH = {"python": [PY], "node": ["npx"], "git": ["git"], "uv": ["uv"], "claude": ["claude"], "ffmpeg": ["ffmpeg"], "brew": ["brew"]}

EXTRA_PATHS = [str(Path.home() / ".local" / "bin"), str(Path.home() / ".cargo" / "bin")]

def tem(req):
    alvo = WHICH.get(req, [req])
    if any(shutil.which(x) for x in alvo):
        return True
    # ferramentas recém-instaladas (uv tool) ficam em ~/.local/bin antes do terminal ser reaberto
    return any(shutil.which(x, path=os.pathsep.join(EXTRA_PATHS)) for x in alvo)

def cmds_para_so(cmd):
    if not cmd:
        return []
    lst = cmd.get(SO) or cmd.get("all") or []
    out = []
    for x in lst:
        x = re.sub(r"\bpython -m pip\b", f"{PY} -m pip", x)
        x = x.replace("~/", str(Path.home()).replace("\\", "/") + "/")
        out.append(x)
    return out

def rodar(cmd, cwd=None, dry=False):
    print(c(f"  $ {cmd}", DIM))
    if dry:
        return True
    try:
        r = subprocess.run(cmd, shell=True, cwd=cwd)
        return r.returncode == 0
    except Exception as e:  # noqa
        print(c(f"  erro: {e}", BAD))
        return False

def slug(s):
    s = re.sub(r"[^\w\- ]", "", s.lower(), flags=re.UNICODE).strip()
    return re.sub(r"[\s_]+", "-", s) or "projeto"

# ---------- passos do assistente
def listar():
    titulo("Workflows do manual")
    for gk, g in DATA["grupos"].items():
        ws = [w for w in DATA["workflows"] if w["grupo"] == gk]
        if not ws:
            continue
        print(c(f"\n{g['nome']}", B) + c(f" — {g['desc']}", DIM))
        for w in ws:
            rec = c(" ★ recomendado", GOLD) if w.get("recomendado") else ""
            print(f"  {w['id']}  {w['nome']}{rec}\n      {c(w['resultado'], DIM)}\n      custo: {w['custo']} · setup: {w['setup']}")

def escolher_workflow(auto):
    titulo("1. Qual é o seu objetivo?")
    grupos = [(k, g["nome"] + c(" — " + g["desc"], DIM)) for k, g in DATA["grupos"].items()]
    gk = escolher("Escolha a área:", grupos, grupos[0][0], auto)
    ws = [w for w in DATA["workflows"] if w["grupo"] == gk]
    if len(ws) == 1:
        return ws[0]["id"]
    ops = [(w["id"], f"{w['nome']}{' ★' if w.get('recomendado') else ''}\n     {c(w['resultado'], DIM)}") for w in ws]
    pad = next((w["id"] for w in ws if w.get("recomendado")), ws[0]["id"])
    return escolher("Escolha o tipo de trabalho:", ops, pad, auto)

def mostrar_combinacao(w, sel):
    print()
    for e in w["etapas"]:
        tid = sel.get(e["id"])
        if tid:
            t = TOOLS[tid]
            st = t.get("github", {}) or {}
            estrelas = f" ★{st['stars']:,}".replace(",", ".") if st.get("stars") else ""
            print(f"  {e['etapa']:<28} {c(t['nome'], B)}{c(estrelas, GOLD)}  {c(t['custo'], OK if t['custo'].startswith('Grátis') else BAD)}")
        elif e["principal"] is None and not e["alternativas"]:
            print(f"  {e['etapa']:<28} {c(e['nota'] or '—', DIM)}")
        else:
            print(f"  {e['etapa']:<28} {c('(não usar)', DIM)}")
        alts = [TOOLS[a]["nome"] for a in e["alternativas"] if a != tid]
        if alts:
            print(c(f"  {'':<28} alternativas: {', '.join(alts)}", DIM))

def fazer_perguntas(w, respostas, auto):
    titulo(f"2. Perguntas — {w['nome']}")
    qs = w["perguntas"]
    # pergunta de custo primeiro: define se opções pagas aparecem
    qs = sorted(qs, key=lambda q: 0 if q["id"] == "pago" else 1)
    for q in qs:
        if q["id"] in respostas:
            continue
        if q["tipo"] == "texto":
            respostas[q["id"]] = perguntar(c(q["pergunta"], B), q.get("padrao", ""), auto)
        else:
            ops = q["opcoes"]
            if respostas.get("pago") == "nao":
                ops = [o for o in ops if not o.get("pago")]
            pad = q.get("padrao")
            if pad not in [o["valor"] for o in ops]:
                pad = ops[0]["valor"]
            respostas[q["id"]] = escolher(q["pergunta"], [(o["valor"], o["rotulo"]) for o in ops], pad, auto)
    return respostas

def selecionar(w, respostas):
    sel = {e["id"]: e["principal"] for e in w["etapas"]}
    for q in w["perguntas"]:
        for o in q.get("opcoes", []):
            if o["valor"] == respostas.get(q["id"]) and o.get("escolhe"):
                sel.update(o["escolhe"])
    avisos = []
    if respostas.get("pago") == "nao":
        for k, tid in list(sel.items()):
            if tid and TOOLS[tid]["custo"] == "Pago":
                sel[k] = None
                avisos.append(f"{TOOLS[tid]['nome']} é pago e foi retirado (você escolheu só grátis).")
    if respostas.get("gpu") == "nao" and "ltx" in sel.values():
        avisos.append("LTX 2.5 precisa de placa de vídeo. Sem GPU, prefira o LongCat no navegador ou um gerador online.")
    return sel, avisos

def montar_plano(sel):
    usados = [t for t in dict.fromkeys(x for x in sel.values() if x)]
    if "skillspector" in usados:  # segurança primeiro
        usados.remove("skillspector")
        usados.insert(0, "skillspector")
    reqs = []
    for tid in usados:
        ins = TOOLS[tid].get("instalacao") or {}
        for r in ins.get("requer", []):
            if r not in reqs:
                reqs.append(r)
        if ins.get("modo") == "plugin" and "claude" not in reqs:
            reqs.append("claude")
    passos = []
    if SO == "mac" and not tem("brew") and any(
            (DATA["prerequisitos"].get(r, {}).get("cmd", {}).get("mac") or [""])[0].startswith("brew") for r in reqs if not tem(r)):
        passos.append({"id": "brew", "nome": "Homebrew", "tipo": "pre",
                       "cmds": ['/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"'], "ok": False})
    for r in reqs:
        pre = DATA["prerequisitos"].get(r)
        if not pre:
            continue
        passos.append({"id": r, "nome": pre["nome"], "tipo": "pre", "cmds": cmds_para_so(pre["cmd"]), "ok": tem(r)})
    for tid in usados:
        t = TOOLS[tid]
        ins = t.get("instalacao") or {"modo": "manual", "cmd": {}, "nota": "Veja o README do projeto."}
        passos.append({"id": tid, "nome": t["nome"], "tipo": ins["modo"], "cmds": cmds_para_so(ins.get("cmd")),
                       "scan": ins.get("scan"), "nota": ins.get("nota"), "verificar": ins.get("verificar"),
                       "custo": t["custo"], "ok": False})
    return passos

def instalar(passos, auto, dry, pasta):
    titulo("4. Instalação passo a passo")
    print(c("Cada passo pede confirmação. 'n' pula; você pode rodar depois pelo PASSO-A-PASSO.md.\n", DIM))
    for i, p in enumerate(passos, 1):
        cab = f"[{i}/{len(passos)}] {p['nome']}"
        if p["tipo"] in ("app", "conector", "site"):
            print(c(cab, B) + c(f"  — {p.get('nota')}", DIM))
            p["ok"] = True
            continue
        if p["tipo"] == "pre" and p["ok"]:
            print(c(cab, B) + c("  — já instalado ✓", OK))
            continue
        if p.get("verificar") and not dry and subprocess.run(p["verificar"], shell=True, capture_output=True).returncode == 0:
            print(c(cab, B) + c("  — já instalado ✓", OK))
            p["ok"] = True
            continue
        print(c(cab, B))
        if p.get("nota"):
            print(c(f"  {p['nota']}", DIM))
        if not p["cmds"]:
            print(c("  Sem comando automático para o seu sistema: veja o README.", BAD))
            continue
        if p.get("scan"):
            if tem("skillspector") and not dry:
                print(c("  Verificando segurança com o SkillSpector…", GOLD))
                exe = shutil.which("skillspector") or shutil.which("skillspector", path=os.pathsep.join(EXTRA_PATHS))
                r = subprocess.run(f'"{exe}" scan {p['scan']} --no-llm', shell=True, capture_output=True, text=True)
                saida = (r.stdout or "") + (r.stderr or "")
                print("  " + "\n  ".join(saida.strip().splitlines()[-12:]))
                if not confirmar("  Pelo relatório acima, instalar?", True, auto):
                    continue
            elif dry:
                print(c(f"  (simulação) aqui rodaria: skillspector scan {p['scan']} --no-llm", DIM))
            else:
                print(c(f"  SkillSpector indisponível: confira {p['scan']} antes de instalar.", BAD))
        for cmd in p["cmds"]:
            print(c(f"  $ {cmd}", DIM))
        if not confirmar("  Executar agora?", True, auto):
            continue
        ok = all(rodar(cmd, cwd=pasta, dry=dry) for cmd in p["cmds"])
        p["ok"] = ok
        if dry:
            p["ok"] = False
            print(c("  (simulação: nada foi executado)", DIM))
        else:
            print(c("  ✓ pronto" if ok else "  ✗ falhou: veja a mensagem acima e o PASSO-A-PASSO.md", OK if ok else BAD))
    return passos

def criar_projeto(w, respostas, sel, passos, base):
    nome = respostas.get("nome") or "meu-projeto"
    pasta = Path(base).expanduser().resolve() / slug(nome)
    pasta.mkdir(parents=True, exist_ok=True)
    for sub in w.get("pastas", []):
        (pasta / sub).mkdir(exist_ok=True)
    hoje = datetime.date.today().isoformat()
    usados = [(e, TOOLS[sel[e["id"]]]) for e in w["etapas"] if sel.get(e["id"])]
    rot = {}
    for q in w["perguntas"]:
        v = respostas.get(q["id"])
        o = next((o for o in q.get("opcoes", []) if o["valor"] == v), None)
        rot[q["pergunta"]] = o["rotulo"] if o else v

    def link(t):
        g = t.get("github") or {}
        return g.get("url") or t.get("site") or ""

    # projeto.json + plano
    (pasta / ".manual").mkdir(exist_ok=True)
    (pasta / ".manual" / "projeto.json").write_text(json.dumps(
        {"criado": hoje, "workflow": w["id"], "respostas": respostas, "ferramentas": {k: v for k, v in sel.items() if v},
         "sistema": SO, "manual": str(ROOT)}, ensure_ascii=False, indent=1), encoding="utf-8")
    (pasta / ".manual" / "plano.json").write_text(json.dumps(passos, ensure_ascii=False, indent=1), encoding="utf-8")

    # CLAUDE.md do projeto
    L = [f"# {nome}", "", f"Projeto criado em {hoje} a partir do workflow **{w['id']} — {w['nome']}** do Manual de Ferramentas.",
         "Responda sempre em português.", "", "## Objetivo", w["para"], "", f"**Resultado esperado:** {w['resultado']}", "",
         "## Escolhas feitas na instalação"] + [f"- {k}: {v}" for k, v in rot.items()] + ["",
         "## Ferramentas deste projeto", "| Etapa | Ferramenta | Custo | Link |", "| --- | --- | --- | --- |"]
    L += [f"| {e['etapa']} | {t['nome']} | {t['custo']} | {link(t)} |" for e, t in usados]
    dest = [(t, k) for e, t in usados for k in (t.get("skills_destaque") or [])]
    if dest:
        L += ["", "## Skills em destaque (comandos)"]
        vistos = set()
        for t, k in dest:
            if (t["id"], k["nome"]) in vistos:
                continue
            vistos.add((t["id"], k["nome"]))
            L.append(f"- **{k['nome']}** (`{k['comando']}`, {t['nome']}): {k['faz']}")
    L += ["", "## Regras", "1. Grátis e local primeiro. Nada pago, nenhum conector que gaste créditos (ElevenLabs etc.) sem pedir antes.",
          "2. Antes de instalar qualquer skill ou plugin de terceiros, rode `skillspector scan <url> --no-llm` e mostre o resultado.",
          "3. Mostre roteiro, layout ou prévia para aprovação antes de renderizar ou publicar.",
          f"4. Arquivos finais em `{(w.get('pastas') or ['saida'])[-1]}/`.", ""]
    if respostas.get("marca"):
        L += ["## Marca", f"Ver `marca/marca.md`: {respostas['marca']}", ""]
    if w.get("lacuna"):
        L += ["## Lacuna conhecida", w["lacuna"], ""]
    L += ["## Passo a passo", *[f"{i}. {p}" for i, p in enumerate(w["passos"], 1)], "",
          "## Primeiro prompt", "```", w["prompt"], "```", ""]
    (pasta / "CLAUDE.md").write_text("\n".join(L), encoding="utf-8")

    # PASSO-A-PASSO.md
    P = [f"# Passo a passo — {nome}", "", f"Workflow {w['id']} · {w['nome']} · sistema: {SO}", "",
         "## 1. Instalação", "Marque [x] o que já fez. Se algo falhou, rode o comando de novo ou peça ajuda ao Claude.", ""]
    for p in passos:
        marca = "x" if p.get("ok") else " "
        P.append(f"- [{marca}] **{p['nome']}**" + (f" — {p['nota']}" if p.get("nota") else ""))
        if p.get("scan"):
            P.append(f"  - Segurança: `skillspector scan {p['scan']} --no-llm`")
        for cmd in p["cmds"]:
            P.append(f"  - `{cmd}`")
    P += ["", "## 2. Trabalho", *[f"- [ ] {s}" for s in w["passos"]], "", "## 3. Começar agora", "```",
          f"cd \"{pasta}\"", "claude", "```", "Depois cole o primeiro prompt:", "", f"> {w['prompt']}", ""]
    (pasta / "PASSO-A-PASSO.md").write_text("\n".join(P), encoding="utf-8")

    if respostas.get("marca"):
        mdir = pasta / ("marca" if (pasta / "marca").exists() else "design" if (pasta / "design").exists() else ".")
        (mdir / "marca.md").write_text(
            f"# Marca\n\n{respostas['marca']}\n\n- Logo: coloque o arquivo aqui (ex.: logo.png)\n- Tom: direto, acolhedor, sem jargão\n",
            encoding="utf-8")
    gi = pasta / ".gitignore"
    if not gi.exists():
        gi.write_text("node_modules/\n.venv/\n__pycache__/\n*.mp4\n*.mov\nsaida/\n", encoding="utf-8")
    return pasta

def main():
    ap = argparse.ArgumentParser(description="Monta um projeto a partir de um workflow do manual.")
    ap.add_argument("--workflow")
    ap.add_argument("--pasta", default=".")
    ap.add_argument("--respostas")
    ap.add_argument("--sim", action="store_true")
    ap.add_argument("--so-guia", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--listar", action="store_true")
    a = ap.parse_args()
    if a.listar:
        listar()
        return
    auto = a.sim
    print(c("\n  TR  Manual de Ferramentas — novo projeto", GOLD))
    print(c(f"  sistema: {SO} · {len(TOOLS)} ferramentas · {len(WFS)} workflows", DIM))

    wid = a.workflow.upper() if a.workflow else escolher_workflow(auto)
    if wid not in WFS:
        sys.exit(f"Workflow {wid} não existe. Use --listar.")
    w = WFS[wid]
    print(c(f"\n{w['id']} · {w['nome']}", B))
    print(f"{w['para']}\n{c('Resultado: ' + w['resultado'], DIM)}\ncusto: {w['custo']} · setup: {w['setup']}")
    if w.get("lacuna"):
        print(c(f"Atenção: {w['lacuna']}", BAD))

    respostas = json.loads(Path(a.respostas).read_text(encoding="utf-8")) if a.respostas else {}
    respostas = fazer_perguntas(w, respostas, auto)
    sel, avisos = selecionar(w, respostas)

    titulo("3. Combinação escolhida")
    mostrar_combinacao(w, sel)
    for av in avisos:
        print(c("  ! " + av, BAD))
    passos = montar_plano(sel)
    faltam = [p["nome"] for p in passos if p["tipo"] == "pre" and not p["ok"]]
    print(c(f"\n  Pré-requisitos que faltam no seu computador: {', '.join(faltam) if faltam else 'nenhum ✓'}", DIM))
    print(c(f"  Passos de instalação: {len(passos)}", DIM))

    base = Path(a.pasta)
    if not a.so_guia and not auto:
        if not confirmar("\nInstalar agora, passo a passo?", True, auto):
            a.so_guia = True
    if not a.so_guia:
        passos = instalar(passos, auto, a.dry_run, str(base.resolve()))
    pasta = criar_projeto(w, respostas, sel, passos, base)

    titulo("Pronto!")
    print(f"Projeto criado em: {c(str(pasta), B)}")
    print("Arquivos: CLAUDE.md (instruções para o Claude), PASSO-A-PASSO.md (checklist), .manual/ (escolhas e plano)")
    pend = [p["nome"] for p in passos if not p.get("ok") and p["tipo"] not in ("app", "conector", "site")]
    if pend:
        print(c(f"Ainda falta instalar: {', '.join(pend)} (comandos no PASSO-A-PASSO.md)", BAD))
    print(c("\nPara começar:", B))
    print(f"  cd \"{pasta}\"\n  claude")
    print(c("\nPrimeiro prompt:", B) + f"\n  {w['prompt']}\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nCancelado.")
