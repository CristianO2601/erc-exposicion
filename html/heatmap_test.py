# -*- coding: utf-8 -*-
"""heatmap_test.py — Render standalone del heat map KDIGO CGA para checkpoint visual."""
from pathlib import Path

CELLS = {
    # (G, A): (riesgo, color)
    ("G1","A1"): ("sin ERC si no hay marcadores", "verde"),
    ("G1","A2"): ("moderado", "amarillo"),
    ("G1","A3"): ("alto", "naranja"),
    ("G2","A1"): ("sin ERC si no hay marcadores", "verde"),
    ("G2","A2"): ("moderado", "amarillo"),
    ("G2","A3"): ("alto", "naranja"),
    ("G3a","A1"): ("moderado", "amarillo"),
    ("G3a","A2"): ("alto", "naranja"),
    ("G3a","A3"): ("muy alto", "rojo"),
    ("G3b","A1"): ("alto", "naranja"),
    ("G3b","A2"): ("muy alto", "rojo"),
    ("G3b","A3"): ("muy alto", "rojo-oscuro"),
    ("G4","A1"): ("muy alto", "rojo"),
    ("G4","A2"): ("muy alto", "rojo-oscuro"),
    ("G4","A3"): ("muy alto", "rojo-oscuro"),
    ("G5","A1"): ("muy alto", "rojo-oscuro"),
    ("G5","A2"): ("muy alto", "rojo-oscuro"),
    ("G5","A3"): ("muy alto", "rojo-oscuro"),
}
COLORS = {
    "verde": {"bg": "#D9F2E5", "edge": "#1E8C5A"},
    "amarillo": {"bg": "#FCF3CF", "edge": "#C9A40B"},
    "naranja": {"bg": "#FDE5CC", "edge": "#C96A1B"},
    "rojo": {"bg": "#F9D5D2", "edge": "#B33A3A"},
    "rojo-oscuro": {"bg": "#F2B8B3", "edge": "#8E2420"},
}
G_ROWS = [
    ("G1", "≥90", "Normal o alta"),
    ("G2", "60-89", "Levemente ↓"),
    ("G3a", "45-59", "Leve-moderada ↓"),
    ("G3b", "30-44", "Moderada-severa ↓"),
    ("G4", "15-29", "Severamente ↓"),
    ("G5", "<15", "Falla renal"),
]
A_COLS = [
    ("A1", "<30", "Normal o levemente ↑"),
    ("A2", "30-299", "Moderadamente ↑"),
    ("A3", "≥300", "Severamente ↑"),
]

def build():
    head = """<style>
.hm{border-collapse:separate;border-spacing:6px;font-family:'Segoe UI',system-ui,sans-serif}
.hm th{color:#22303F;font-size:21px;padding:8px 10px;text-align:center;vertical-align:middle}
.hm .axl{font-weight:700;color:#1F3A5F;font-size:22px}
.hm .gname,.hm .aname{font-weight:700;color:#1F3A5F;font-size:24px}
.hm .gdet,.hm .adet{font-size:17px;color:#5D6D7E;font-weight:400}
.hm td.cell{width:200px;height:88px;border-radius:12px;border:3px solid;text-align:center;
  font-size:18px;font-weight:600;color:#22303F;padding:6px;box-shadow:0 2px 6px rgba(31,58,95,.08)}
.legend{display:flex;gap:14px;margin-top:10px;justify-content:center;flex-wrap:wrap}
.legend span{display:inline-flex;align-items:center;gap:6px;font-size:16px;color:#5D6D7E}
.dot{width:16px;height:16px;border-radius:4px;display:inline-block;border:2px solid}
</style>"""
    rows = [f'<tr><th class="axl" rowspan="7" style="writing-mode:vertical-rl;transform:rotate(180deg)">TFG (mL/min/1.73 m²)</th><th></th>'
            + "".join(f'<th class="aname">{a}<div class="adet">{u} mg/g<br>{d}</div></th>' for a, u, d in A_COLS) + "</tr>"]
    for g, u, d in G_ROWS:
        rows.append(f'<tr><th class="gname">{g} <span class="gdet">{u} · {d}</span></th>')
        for a, _, _ in A_COLS:
            riesgo, color = CELLS[(g, a)]
            c = COLORS[color]
            rows.append(f'<td class="cell" style="background:{c["bg"]};border-color:{c["edge"]}">{riesgo}</td>')
        rows.append("</tr>")
    rows.append('<tr><th></th><th class="axl" colspan="3">Albuminuria (ACR, mg/g)</th></tr>')
    leg = "".join(f'<span><i class="dot" style="background:{v["bg"]};border-color:{v["edge"]}"></i>{k}</span>'
                  for k, v in [("Bajo", COLORS["verde"]), ("Moderado", COLORS["amarillo"]),
                               ("Alto", COLORS["naranja"]), ("Muy alto", COLORS["rojo"]),
                               ("Crítico", COLORS["rojo-oscuro"])])
    return head + '<table class="hm">' + "".join(rows) + '</table><div class="legend">' + leg + "</div>"

if __name__ == "__main__":
    html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><body style="background:#fff;padding:30px">
    <h2 style="font-family:Segoe UI;color:#1F3A5F">Heat map KDIGO CGA (pronóstico de ERC)</h2>{build()}</body></html>"""
    Path(__file__).with_name("heatmap_test.html").write_text(html, encoding="utf-8")
    print("OK heatmap_test.html")
