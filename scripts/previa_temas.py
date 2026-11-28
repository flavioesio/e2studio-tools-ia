"""Gera docs/previa-temas.html: o site atual com 3 direções visuais alternáveis por um seletor.
Não altera o site oficial (docs/index.html)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
html = (ROOT / "docs/index.html").read_text(encoding="utf-8")

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Fraunces:opsz,wght@9..144,500;9..144,700&family=Orbitron:wght@500;700&display=swap" rel="stylesheet">'

CSS = r"""
<style id="temas">
/* ===== A · Luxo sóbrio ===== */
html[data-tema=luxo]{--bg:#060606;--panel:#0e0d0c;--line:#24211c;--gold:#c8a464;--gold2:#e2c98f;--neon:#c8a464;--cyan:#c8a464;--neon2:#7a0f16;--red:#b3141c;--glass:rgba(14,13,12,.92);--glass2:rgba(18,17,15,.9);--edge:rgba(200,164,100,.18)}
html[data-tema=luxo] .aurora,html[data-tema=luxo] .bg-grid{display:none}
html[data-tema=luxo] #fx{opacity:.35}
html[data-tema=luxo] h1,html[data-tema=luxo] h2,html[data-tema=luxo] h3,html[data-tema=luxo] .hero h2{font-family:"Cormorant Garamond",Georgia,serif!important;font-weight:600!important;letter-spacing:0!important}
html[data-tema=luxo] .hero h2{font-size:64px!important;line-height:1.02}
html[data-tema=luxo] .hero h2,html[data-tema=luxo] .hero h2 *{background:none!important;-webkit-text-fill-color:#efe6d2!important;color:#efe6d2!important}
html[data-tema=luxo] .card,html[data-tema=luxo] .wf2,html[data-tema=luxo] .empc,html[data-tema=luxo] .stat,html[data-tema=luxo] .goal,html[data-tema=luxo] .et,html[data-tema=luxo] .ntool{box-shadow:none!important;backdrop-filter:none!important;border-radius:6px!important;border-color:#24211c!important}
html[data-tema=luxo] .card:hover,html[data-tema=luxo] .et:hover,html[data-tema=luxo] .ntool:hover{border-color:var(--gold)!important;transform:none!important}
html[data-tema=luxo] .goal.on,html[data-tema=luxo] nav button.on{background:transparent!important;border:1px solid var(--gold)!important;animation:none!important;box-shadow:none!important}
html[data-tema=luxo] .tabs button.on{background:transparent!important;border-color:transparent!important;border-bottom:1px solid var(--red)!important;border-radius:0!important}
html[data-tema=luxo] .logo{animation:none!important;box-shadow:0 0 0 1px rgba(200,164,100,.5)!important;border-radius:4px!important}
html[data-tema=luxo] .hero .typed{color:var(--gold2)!important}
html[data-tema=luxo] .progress{background:var(--gold)!important;box-shadow:none!important}

/* ===== B · Tecnológico ===== */
html[data-tema=tech]{--bg:#050507;--panel:#0b0b10;--gold:#f3c969;--gold2:#ffd98a;--neon:#ff2a3a;--cyan:#ff2a3a;--neon2:#f3c969;--red:#ff2a3a;--glass:rgba(12,10,16,.55);--edge:rgba(255,42,58,.28)}
html[data-tema=tech] .aurora{opacity:.32!important}
html[data-tema=tech] .bg-grid{opacity:1!important;background-size:32px 32px!important;filter:hue-rotate(-40deg) saturate(1.6)}
html[data-tema=tech] body:after{content:"";position:fixed;inset:0;z-index:1;pointer-events:none;background:repeating-linear-gradient(0deg,rgba(255,255,255,.025) 0 1px,transparent 1px 3px)}
html[data-tema=tech] h1,html[data-tema=tech] .hero h2,html[data-tema=tech] .wfh,html[data-tema=tech] .emph h3,html[data-tema=tech] .cathead h2{font-family:"Orbitron","Space Grotesk",sans-serif!important;letter-spacing:.02em!important}
html[data-tema=tech] .hero h2{font-size:48px!important}
html[data-tema=tech] .card,html[data-tema=tech] .wf2,html[data-tema=tech] .empc,html[data-tema=tech] .et,html[data-tema=tech] .ntool,html[data-tema=tech] .stat{border-color:rgba(255,42,58,.28)!important;clip-path:polygon(0 0,calc(100% - 14px) 0,100% 14px,100% 100%,14px 100%,0 calc(100% - 14px));border-radius:0!important}
html[data-tema=tech] .card:hover,html[data-tema=tech] .et:hover,html[data-tema=tech] .ntool:hover{box-shadow:0 0 30px rgba(255,42,58,.45),inset 0 0 20px rgba(255,42,58,.12)!important;border-color:#ff2a3a!important}
html[data-tema=tech] .stat b,html[data-tema=tech] .nn,html[data-tema=tech] .wid{color:#ff4d5a!important;text-shadow:0 0 12px rgba(255,42,58,.7)}
html[data-tema=tech] .goal.on,html[data-tema=tech] nav button.on{box-shadow:0 0 24px rgba(255,42,58,.5)!important}
html[data-tema=tech] .node:not(:last-child):after{background:linear-gradient(90deg,#ff2a3a,#f3c969)!important;height:2px!important;box-shadow:0 0 10px #ff2a3a}

/* ===== C · Editorial ===== */
html[data-tema=edit]{--bg:#f5f0e6;--panel:#fffdf8;--panel2:#fbf7ef;--line:#e3dccd;--ink:#16130f;--muted:#6b6458;--gold:#9a7428;--gold2:#8a6420;--neon:#9a7428;--cyan:#b3141c;--neon2:#b3141c;--red:#b3141c;--glass:#fffdf8;--glass2:#fbf7ef;--edge:#e3dccd;--goldbg:rgba(154,116,40,.08)}
html[data-tema=edit] body{background:var(--bg)!important;color:var(--ink)!important}
html[data-tema=edit] #fx,html[data-tema=edit] .aurora,html[data-tema=edit] .bg-grid{display:none!important}
html[data-tema=edit] header{background:rgba(245,240,230,.92)!important;border-bottom:1px solid var(--line)!important;border-image:none!important}
html[data-tema=edit] h1,html[data-tema=edit] h2,html[data-tema=edit] h3,html[data-tema=edit] .hero h2{font-family:"Fraunces",Georgia,serif!important;color:var(--ink)!important;letter-spacing:-.02em!important}
html[data-tema=edit] .hero h2{font-size:68px!important;line-height:1}
html[data-tema=edit] .hero h2,html[data-tema=edit] .hero h2 *{background:none!important;-webkit-text-fill-color:var(--ink)!important}
html[data-tema=edit] .card,html[data-tema=edit] .wf2,html[data-tema=edit] .empc,html[data-tema=edit] .stat,html[data-tema=edit] .goal,html[data-tema=edit] .et,html[data-tema=edit] .ntool,html[data-tema=edit] .fbox,html[data-tema=edit] .res,html[data-tema=edit] .chip,html[data-tema=edit] input,html[data-tema=edit] select,html[data-tema=edit] details.why,html[data-tema=edit] .side details{background:#fffdf8!important;color:var(--ink)!important;border-color:var(--line)!important;box-shadow:0 1px 2px rgba(22,19,15,.05),0 8px 24px -12px rgba(22,19,15,.12)!important;backdrop-filter:none!important}
html[data-tema=edit] .card:hover,html[data-tema=edit] .et:hover,html[data-tema=edit] .ntool:hover{border-color:var(--red)!important}
html[data-tema=edit] .card:before,html[data-tema=edit] .card:after{display:none!important}
html[data-tema=edit] .goal.on,html[data-tema=edit] nav button.on,html[data-tema=edit] .chip.on{background:var(--ink)!important;color:#fff!important;border-color:var(--ink)!important;animation:none!important;box-shadow:none!important}
html[data-tema=edit] .goal.on .ic,html[data-tema=edit] .goal.on b{color:#fff!important}
html[data-tema=edit] nav button{color:var(--muted)!important}
html[data-tema=edit] .tabs button.on{background:var(--ink)!important;color:#fff!important;border-color:var(--ink)!important}
html[data-tema=edit] [style*="#d8d3c8"],html[data-tema=edit] .lead,html[data-tema=edit] .wf2t p,html[data-tema=edit] .emph p,html[data-tema=edit] .etp,html[data-tema=edit] .ne,html[data-tema=edit] .mini,html[data-tema=edit] .qopt,html[data-tema=edit] details.why p,html[data-tema=edit] .catdesc,html[data-tema=edit] .card p,html[data-tema=edit] .hero p{color:#3d372e!important}
html[data-tema=edit] .ne,html[data-tema=edit] .nn{background:#fffdf8!important}
html[data-tema=edit] pre.cmd,html[data-tema=edit] .prompt{background:#16130f!important;color:#f5f0e6!important}
html[data-tema=edit] .b,html[data-tema=edit] .cnt{background:#f1ebdf!important;color:#3d372e!important;border-color:#e3dccd!important}
html[data-tema=edit] .b.free{color:#1f7a45!important}html[data-tema=edit] .b.mix{color:#8a6400!important}
html[data-tema=edit] .thumb,html[data-tema=edit] .eth2,html[data-tema=edit] .nth{background:#efe7d8!important}
html[data-tema=edit] .stat b{color:var(--ink)!important;-webkit-text-fill-color:var(--ink)!important}
html[data-tema=edit] .drawer{background:#fffdf8!important;color:var(--ink)!important}
html[data-tema=edit] details.why summary{color:var(--red)!important}
html[data-tema=edit] .logo{background:#16130f!important;animation:none!important}
html[data-tema=edit] footer{color:var(--muted)}
html[data-tema=edit] .drawer:not(.on){box-shadow:none!important}
html[data-tema=edit] .ntn small.free,html[data-tema=edit] .etm .free{color:#1f7a45!important}html[data-tema=edit] .ntn small.mix,html[data-tema=edit] .etm .mix{color:#8a6400!important}
html[data-tema=edit] .mini,html[data-tema=edit] .qopt,html[data-tema=edit] .nopt{border-color:#d9d0bf!important;background:#fbf7ef!important}
html[data-tema=edit] .lac,html[data-tema=edit] .lacb{color:#9b1118!important}

/* ===== seletor da prévia ===== */
#temabar{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);z-index:90;display:flex;gap:6px;align-items:center;padding:7px;border-radius:14px;background:rgba(12,12,14,.92);border:1px solid rgba(255,255,255,.14);box-shadow:0 20px 50px -10px rgba(0,0,0,.6);font:500 13px Inter,sans-serif;color:#fff;backdrop-filter:blur(12px);max-width:calc(100vw - 20px);overflow-x:auto}
#temabar span{padding:0 8px;color:#a39f96;white-space:nowrap}
#temabar button{all:unset;cursor:pointer;padding:8px 12px;border-radius:9px;white-space:nowrap;color:#ddd}
#temabar button.on{background:#fff;color:#111}
#temadesc{transition:opacity .4s;position:fixed;left:50%;bottom:72px;transform:translateX(-50%);z-index:90;padding:8px 14px;border-radius:10px;background:rgba(12,12,14,.88);color:#e6e1d6;font:13px Inter,sans-serif;max-width:min(640px,calc(100vw - 20px));text-align:center}
</style>
"""

BAR = r"""
<div id="temadesc"></div>
<div id="temabar"><span>Prévia</span>
<button data-t="">Atual</button><button data-t="luxo">A · Luxo sóbrio</button><button data-t="tech">B · Tecnológico</button><button data-t="edit">C · Editorial</button></div>
<script>
{const D={'':'O site como está hoje.','luxo':'Preto profundo, dourado discreto, títulos em serifa elegante, sem brilhos. O vermelho aparece só nos detalhes ativos.','tech':'Mais neon vermelho, grade e linhas de varredura, cantos cortados, números brilhando e títulos em fonte futurista.','edit':'Fundo claro cor de papel, títulos grandes em serifa, cartões brancos e nenhum efeito de fundo. Preto, dourado e vermelho como tinta.'};
const set=t=>{if(t)document.documentElement.dataset.tema=t;else delete document.documentElement.dataset.tema;document.querySelectorAll('#temabar button').forEach(b=>b.classList.toggle('on',b.dataset.t===t));const d=document.getElementById('temadesc');d.textContent=D[t];d.style.opacity=1;clearTimeout(window.__td);window.__td=setTimeout(()=>d.style.opacity=0,4500)};
document.querySelectorAll('#temabar button').forEach(b=>b.onclick=()=>set(b.dataset.t));
const q=new URLSearchParams(location.search).get('tema')||'luxo';set(q);}
</script>
"""

out = html.replace("</head>", FONTS + CSS + "</head>", 1)
i = out.rindex("</body>")
out = out[:i] + BAR + out[i:]
(ROOT / "docs/previa-temas.html").write_text(out, encoding="utf-8")
print("ok: docs/previa-temas.html")
