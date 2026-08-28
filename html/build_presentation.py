# -*- coding: utf-8 -*-
"""
build_presentation.py — Genera la presentación ERC (HTML interactivo) desde slides_data.py
Diseño: 1920x1080 por slide, fondo claro médico, escalado JS para encajar viewport.
Uso: python build_presentation.py  (desde html/)
"""
import sys, json, importlib.util
from pathlib import Path

HERE = Path(__file__).parent

def load_slides():
    modname = sys.argv[1] if len(sys.argv) > 1 else "slides_data"
    spec = importlib.util.spec_from_file_location(modname, HERE / f"{modname}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.SLIDES, mod.META

HTML_HEAD = """<!DOCTYPE html>
<html lang="es-MX">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__TITLE__</title>
<style>
:root{
  --navy:#1F3A5F; --blue:#2E6DA4; --blue-light:#DCEAF7; --orange:#C96A1B; --orange-light:#FCEBD9;
  --green:#1E8C5A; --green-light:#D9F2E5; --red:#B33A3A; --red-light:#F9E0DE;
  --bg:#FFFFFF; --panel:#F7FAFD; --line:#D5DEE8; --text:#22303F; --muted:#5D6D7E;
  --font:'Segoe UI',system-ui,-apple-system,Roboto,'Helvetica Neue',Arial,sans-serif;
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%}
body{font-family:var(--font);background:#E8EDF2;color:var(--text);overflow:hidden}
#stage{position:fixed;inset:0;display:flex;align-items:center;justify-content:center}
#deck{width:1920px;height:1080px;position:relative;transform-origin:center center;
  background:var(--bg);box-shadow:0 12px 48px rgba(31,58,95,.18);border-radius:6px}
.slide{position:absolute;inset:0;display:none;flex-direction:column;background:var(--bg);overflow:hidden;border-radius:6px}
.slide.active{display:flex}
.slide-head{padding:36px 64px 24px;background:linear-gradient(90deg,var(--navy) 0%,var(--blue) 100%);color:#fff;flex:0 0 auto}
.slide-head h2{font-size:52px;font-weight:700;line-height:1.15;letter-spacing:-.5px}
.slide-head .kicker{font-size:22px;font-weight:600;text-transform:uppercase;letter-spacing:2.5px;opacity:.85;margin-bottom:6px}
.slide-body{flex:1;padding:36px 64px;display:flex;flex-direction:column;gap:22px;min-height:0}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:26px;flex:1;min-height:0}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;flex:1;min-height:0}
.col{display:flex;flex-direction:column;gap:20px;min-height:0}
.card{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:24px 28px;box-shadow:0 2px 10px rgba(31,58,95,.05)}
.card h3{color:var(--navy);font-size:29px;font-weight:700;margin-bottom:14px;padding-bottom:10px;border-bottom:3px solid var(--blue)}
.card ul{list-style:none}
.card li{position:relative;padding-left:34px;margin-bottom:11px;font-size:24.5px;line-height:1.45}
.card li::before{content:"▸";position:absolute;left:4px;color:var(--blue);font-weight:700}
.card li b,.card li strong{color:var(--navy)}
.hl{background:var(--blue-light);padding:1px 9px;border-radius:5px;font-weight:600}
.alert{background:var(--red-light);border-left:6px solid var(--red);padding:13px 18px;border-radius:0 8px 8px 0;margin:10px 0;font-size:24px}
.pearl{background:var(--orange-light);border-left:6px solid var(--orange);padding:13px 18px;border-radius:0 8px 8px 0;margin:10px 0;font-size:24px}
.good{background:var(--green-light);border-left:6px solid var(--green);padding:13px 18px;border-radius:0 8px 8px 0;margin:10px 0;font-size:24px}
table{width:100%;border-collapse:collapse;font-size:22.5px;margin-top:6px}
th{background:var(--navy);color:#fff;font-weight:600;padding:11px 14px;text-align:left}
td{padding:10px 14px;border-bottom:1px solid var(--line)}
tr:nth-child(even) td{background:var(--panel)}
.slide-foot{flex:0 0 auto;background:var(--panel);border-top:1px solid var(--line);padding:14px 64px;font-size:17px;color:var(--muted)}
.slide-foot .cnum{font-family:Consolas,monospace}
/* barra progreso */
#progress{position:fixed;left:0;top:0;height:6px;background:linear-gradient(90deg,var(--blue),var(--green));z-index:50;transition:width .25s}
/* nav */
#nav{position:fixed;bottom:22px;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:16px;
  background:rgba(31,58,95,.94);padding:10px 22px;border-radius:40px;box-shadow:0 8px 30px rgba(0,0,0,.25);z-index:100}
#nav button{background:transparent;border:2px solid #7FB3E0;color:#fff;width:46px;height:46px;border-radius:50%;
  cursor:pointer;font-size:20px;display:flex;align-items:center;justify-content:center;transition:.15s}
#nav button:hover:not(:disabled){background:var(--blue);transform:scale(1.06)}
#nav button:disabled{opacity:.3;cursor:default;border-color:#8FA6BC}
#counter{color:#fff;font-family:Consolas,monospace;font-size:19px;min-width:86px;text-align:center}
#hint{position:fixed;bottom:24px;right:26px;color:#8AA0B5;font-size:13px;z-index:90;font-family:Consolas,monospace}
/* overview */
#overview{position:fixed;inset:0;background:rgba(232,237,242,.98);z-index:200;display:none;overflow-y:auto;padding:50px}
#overview.open{display:block}
#overview .ovgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;max-width:1700px;margin:0 auto}
.ovthumb{background:#fff;border:2px solid var(--line);border-radius:8px;cursor:pointer;padding:14px;min-height:120px;transition:.15s}
.ovthumb:hover{border-color:var(--blue);transform:translateY(-3px)}
.ovthumb.cur{border-color:var(--orange);box-shadow:0 4px 16px rgba(201,106,27,.25)}
.ovthumb .n{font-family:Consolas,monospace;color:var(--blue);font-size:15px;font-weight:700}
.ovthumb .t{font-size:17px;font-weight:600;color:var(--navy);margin-top:4px;line-height:1.3}
/* animaciones entrada */
.slide.active .anim{animation:up .45s ease both}
.slide.active .anim:nth-child(2){animation-delay:.08s}
.slide.active .anim:nth-child(3){animation-delay:.16s}
.slide.active .anim:nth-child(4){animation-delay:.24s}
@keyframes up{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
/* heat map KDIGO (slide 8-9) */
.hm{border-collapse:separate;border-spacing:5px;margin:0 auto;table-layout:fixed}
.hm col.c-axl{width:44px}.hm col.c-g{width:250px}.hm col.c-cell{width:178px}
.hm th{background:none !important;color:var(--navy);font-size:20px;padding:6px 8px;text-align:center}
.hm .gname,.hm .aname{font-weight:700;font-size:22px}
.hm .gdet,.hm .adet{font-size:15px;color:var(--muted);font-weight:400}
.hm td.cell{width:172px;height:76px;border-radius:10px;border:3px solid;text-align:center;font-size:17.5px;font-weight:600;color:var(--text);background:#fff}
.hm .axl{font-size:19px !important;letter-spacing:1px}
.hm tr:nth-child(even) td.cell{background:#fff}
/* timeline G1->G5 */
.tl{display:flex;gap:10px;align-items:stretch;margin-top:10px}
.tl .st{flex:1;border-radius:12px;padding:14px 10px;text-align:center;border:3px solid var(--blue);background:var(--panel)}
.tl .st b{font-size:30px;display:block;color:var(--navy)}
.tl .st span{font-size:16.5px;color:var(--muted)}
/* flow / algoritmos */
.flow{display:flex;gap:12px;align-items:stretch;margin-top:8px}
.flow .fs{flex:1;background:var(--panel);border:2px solid var(--line);border-radius:12px;padding:16px 14px;text-align:center}
.flow .fs b{color:var(--navy);font-size:22px}
.flow .fs p{font-size:18px;color:var(--text);margin-top:6px;line-height:1.35}
.flow .arrow{align-self:center;font-size:32px;color:var(--blue);font-weight:700}
@media print{
  body{overflow:visible;background:#fff}
  #stage{position:static;display:block}
  #deck{width:auto;height:auto;transform:none !important;box-shadow:none}
  .slide{position:relative;display:flex !important;width:1920px;height:1080px;page-break-after:always;border-radius:0;inset:auto}
  #nav,#hint,#progress,#overview{display:none !important}
  .slide.active .anim{animation:none}
}
@page{size:1920px 1080px;margin:0}
</style>
</head>
<body>
<div id="progress"></div>
<div id="stage"><div id="deck">__SLIDES_HTML__</div></div>
<div id="overview"><div class="ovgrid">__OVERVIEW__</div></div>
<nav id="nav">
  <button id="prevB" aria-label="Anterior">‹</button>
  <span id="counter">1 / __N__</span>
  <button id="nextB" aria-label="Siguiente">›</button>
</nav>
<div id="hint">← → navegar · G índice · F pantalla completa · 1-9 salto rápido</div>
<script>
const N=__N__;
const slides=[...document.querySelectorAll('.slide')];
let cur=0;
function fit(){const s=Math.min(innerWidth/1920,innerHeight/1080)*0.965;document.getElementById('deck').style.transform=`scale(${s})`;}
addEventListener('resize',fit);fit();
function go(n){if(n<0||n>=N)return;slides[cur].classList.remove('active');cur=n;slides[cur].classList.add('active');
  document.getElementById('counter').textContent=`${cur+1} / ${N}`;
  document.getElementById('progress').style.width=((cur+1)/N*100)+'%';
  document.getElementById('prevB').disabled=cur===0;document.getElementById('nextB').disabled=cur===N-1;
  location.hash=cur+1;}
document.getElementById('prevB').onclick=()=>go(cur-1);
document.getElementById('nextB').onclick=()=>go(cur+1);
addEventListener('keydown',e=>{
  if(e.key==='ArrowRight'||e.key===' '||e.key==='PageDown'){e.preventDefault();go(cur+1);}
  else if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();go(cur-1);}
  else if(e.key==='Home'){go(0);} else if(e.key==='End'){go(N-1);}
  else if(e.key.toLowerCase()==='g'){document.getElementById('overview').classList.toggle('open');}
  else if(e.key.toLowerCase()==='f'){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();}
  else if(/^[1-9]$/.test(e.key)){const t=Math.min(N-1,Math.floor((+e.key-1)/9*N));go(t);}
  else if(e.key==='Escape'){document.getElementById('overview').classList.remove('open');}
});
let tx=0;
addEventListener('touchstart',e=>tx=e.touches[0].clientX,{passive:true});
addEventListener('touchend',e=>{const dx=e.changedTouches[0].clientX-tx;if(Math.abs(dx)>60)go(cur+(dx<0?1:-1));},{passive:true});
document.querySelectorAll('.ovthumb').forEach(t=>t.onclick=()=>{go(+t.dataset.i);document.getElementById('overview').classList.remove('open');});
go(parseInt(location.hash.slice(1))-1||0);
</script>
</body>
</html>"""

def esc(s):
    return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def render_slide(i, s):
    head = f'''<header class="slide-head"><div class="kicker">{esc(s.get("kicker","ERC · Unidad 5 Nefrología"))}</div><h2>{esc(s["title"])}</h2></header>'''
    body = s["body"]  # HTML ya construido por slides_data (control total del layout)
    foot = ""
    if s.get("citations"):
        cits = " · ".join(f'<span class="cnum">[{i+1}]</span> {esc(c)}' for i, c in enumerate(s["citations"]))
        foot = f'<footer class="slide-foot">{cits}</footer>'
    cls = "anim" if i > 0 else ""
    return f'<section class="slide {"active" if i==0 else ""}" id="s{i}">{head}<div class="slide-body {cls}">{body}</div>{foot}</section>'

def main():
    SLIDES, META = load_slides()
    slides_html = "".join(render_slide(i, s) for i, s in enumerate(SLIDES))
    ov = "".join(f'<div class="ovthumb{" cur" if i==0 else ""}" data-i="{i}"><div class="n">{i+1:02d}</div><div class="t">{esc(s["title"])}</div></div>' for i, s in enumerate(SLIDES))
    html = (HTML_HEAD.replace("__TITLE__", META["title"])
            .replace("__SLIDES_HTML__", slides_html)
            .replace("__OVERVIEW__", ov)
            .replace("__N__", str(len(SLIDES))))
    out = HERE / "presentacion_erc.html"
    out.write_text(html, encoding="utf-8")
    print(f"OK {out} slides={len(SLIDES)} bytes={out.stat().st_size}")

if __name__ == "__main__":
    main()
