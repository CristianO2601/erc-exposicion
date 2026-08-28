# -*- coding: utf-8 -*-
"""
slides_data.py — Contenido de la presentación ERC (Unidad 5, Nefrología).
TODO dato trazable a fuente verificada: PMIDs en council/abstracts_pivotantes.txt,
PDFs primarios en council/ (KDIGO2024_full.pdf, INEGI_EDR2023.pdf).
Claves: [K24]=KDIGO 2024 · [INEGI]=INEGI EDR 2023 · [GBD]=GBD2021-MX SciELO ·
[DX]=DAPA-CKD · [EX]=EMPA-KIDNEY · [FX]=FIDELIO · [GX]=FIGARO · [GPC]=IMSS-335 · [S]=StatPearls.
"""
RIESGO_CELLS = {
    ("G1","A1"): ("sin ERC*", "#D9F2E5", "#1E8C5A"), ("G1","A2"): ("moderado", "#FCF3CF", "#C9A40B"), ("G1","A3"): ("alto", "#FDE5CC", "#C96A1B"),
    ("G2","A1"): ("sin ERC*", "#D9F2E5", "#1E8C5A"), ("G2","A2"): ("moderado", "#FCF3CF", "#C9A40B"), ("G2","A3"): ("alto", "#FDE5CC", "#C96A1B"),
    ("G3a","A1"): ("moderado", "#FCF3CF", "#C9A40B"), ("G3a","A2"): ("alto", "#FDE5CC", "#C96A1B"), ("G3a","A3"): ("muy alto", "#F9D5D2", "#B33A3A"),
    ("G3b","A1"): ("alto", "#FDE5CC", "#C96A1B"), ("G3b","A2"): ("muy alto", "#F9D5D2", "#B33A3A"), ("G3b","A3"): ("muy alto", "#F2B8B3", "#8E2420"),
    ("G4","A1"): ("muy alto", "#F9D5D2", "#B33A3A"), ("G4","A2"): ("muy alto", "#F2B8B3", "#8E2420"), ("G4","A3"): ("muy alto", "#F2B8B3", "#8E2420"),
    ("G5","A1"): ("muy alto", "#F2B8B3", "#8E2420"), ("G5","A2"): ("muy alto", "#F2B8B3", "#8E2420"), ("G5","A3"): ("muy alto", "#F2B8B3", "#8E2420"),
}
G_ROWS = [("G1","≥90","normal/alta"), ("G2","60-89","levemente ↓"), ("G3a","45-59","leve-mod ↓"),
          ("G3b","30-44","mod-sev ↓"), ("G4","15-29","severa ↓"), ("G5","<15","falla renal")]
A_COLS = [("A1","<30","normal/leve ↑"), ("A2","30-299","moderada ↑"), ("A3","≥300","severa ↑")]

def heatmap_table():
    h = ('<table class="hm"><colgroup><col class="c-axl"><col class="c-g">'
         '<col class="c-cell"><col class="c-cell"><col class="c-cell"></colgroup>'
         '<tr><th class="axl" rowspan="7" style="writing-mode:vertical-rl;transform:rotate(180deg);font-weight:700;color:#1F3A5F">TFG (mL/min/1.73 m²)</th><th></th>' + "".join(
        f'<th class="aname">{a} <span class="adet">{u} mg/g · {d}</span></th>' for a,u,d in A_COLS) + "</tr>")
    for g,u,d in G_ROWS:
        h += f'<tr><th class="gname">{g} <span class="adet">{u} · {d}</span></th>'
        for a,_,_ in A_COLS:
            label, bg, edge = RIESGO_CELLS[(g,a)]
            h += f'<td class="cell" style="background:{bg};border-color:{edge}">{label}</td>'
        h += "</tr>"
    h += '<tr><th></th><th colspan="3" style="color:#1F3A5F;font-weight:700">Albuminuria — ACR (mg/g)</th></tr></table>'
    return h

SLIDES = [
# ─────────────────────────────── 1 · PORTADA ───────────────────────────────
{
 "kicker": "Nefrología · Unidad 5 · 2º Parcial",
 "title": "Enfermedad Renal Crónica",
 "citations": [],
 "body": f"""
<div style="display:grid;grid-template-columns:1.15fr 1fr;gap:40px;flex:1;align-items:center">
  <div class="card" style="display:flex;flex-direction:column;justify-content:center;gap:18px">
    <div style="font-size:64px">🫘</div>
    <h3 style="border:none;font-size:34px;margin:0">De la definición al freno de la progresión</h3>
    <p style="font-size:26px;color:#5D6D7E">Definición · Factores de riesgo · Epidemiología · Clasificación KDIGO ·
    Tamizaje · Complicaciones · Prevención · Freno a la progresión</p>
    <div class="good" style="font-size:23px"><b>Basada en KDIGO 2024</b> + estadística oficial mexicana (INEGI 2023) — cada cifra con fuente verificada en la parte inferior de cada diapositiva.</div>
  </div>
  <div class="card" style="text-align:center;display:flex;flex-direction:column;justify-content:center;gap:10px">
    <p style="font-size:24px;color:#5D6D7E">Equipo 5</p>
    <p style="font-size:44px;font-weight:700;color:#1F3A5F;line-height:1.3">Kath · Mel · Fer · Cristian</p>
    <p style="font-size:22px;color:#5D6D7E;margin-top:14px">Licenciatura en Medicina · 2026</p>
  </div>
</div>
""",
},
# ─────────────────────────── 2 · CASO CLÍNICO GANCHO ───────────────────────
{
 "kicker": "Caso clínico — hilo conductor",
 "title": "¿Ya es ERC? El caso de la Sra. M.",
 "citations": ["Criterios: KDIGO 2024, Kidney Int 105(4S):S117-S314 — Levin et al., PMID 38519239"],
 "body": """
<div class="grid2">
  <div class="card">
    <h3>Consulta de primer contacto</h3>
    <ul>
      <li><b>Mujer de 58 años</b> con <span class="hl">DM2 de 12 años</span> (A1c 8.2%) e <span class="hl">HTA de 9 años</span>.</li>
      <li>Sin síntomas urinarios ni edemas. Consulta por "revisión de diabetes".</li>
      <li>PA 148/86 mmHg · IMC 31 · sin otros hallazgos.</li>
      <li>Laboratorio: creatinina 1.4 mg/dL → <b>TFGe 48</b> mL/min/1.73 m² (CKD-EPI 2021)</li>
      <li><b>ACR = 450 mg/g</b> · glucosa 172 mg/dL · Hb 11.8 g/dL · K 4.6 mEq/L</li>
    </ul>
  </div>
  <div class="col">
    <div class="card">
      <h3>Pregunta para ustedes</h3>
      <ul>
        <li>¿Esta paciente <b>tiene ERC</b> o solo "creatinina un poco alta"?</li>
        <li>¿Qué más necesito saber antes de etiquetarla?</li>
        <li>¿Qué riesgo tiene si no hago nada hoy?</li>
      </ul>
    </div>
    <div class="pearl"><b>Teaser:</b> al final de la exposición la clasificamos, estratificamos su riesgo y decidimos su tratamiento — con las mismas herramientas que verán en el examen.</div>
  </div>
</div>
""",
},
# ─────────────────────────── 3 · HOJA DE RUTA ──────────────────────────────
{
 "kicker": "Mapa de la unidad",
 "title": "Hoja de ruta (8 temas del temario)",
 "citations": [],
 "body": """
<div class="flow" style="flex-wrap:wrap">
  <div class="fs"><b>1 · Definición</b><p>KDIGO 2024: marcadores + ≥3 meses</p></div>
  <div class="fs"><b>2 · Factores de riesgo</b><p>DM, HTA, CV, y más</p></div>
  <div class="fs"><b>3 · Epidemiología</b><p>Global y México en cifras oficiales</p></div>
  <div class="fs"><b>4 · Clasificación</b><p>Heat map CGA (G × A)</p></div>
</div>
<div class="flow" style="flex-wrap:wrap;margin-top:22px">
  <div class="fs"><b>5 · Tamizaje</b><p>A quién, con qué, cuándo</p></div>
  <div class="fs"><b>6 · Complicaciones</b><p>CV, anemia, MOC, K, acidosis</p></div>
  <div class="fs"><b>7 · Prevención</b><p>Antes de que empiece</p></div>
  <div class="fs"><b>8 · Frenar progresión</b><p>RAAi → SGLT2i → finerenona → metas</p></div>
</div>
<div class="pearl" style="margin-top:22px">⏱ ~20 min ≈ 20 diapositivas (regla de Naegle, <i>PLoS Comput Biol</i> 2021) · cerramos regresando al caso de la Sra. M.</div>
""",
},
# ─────────────────────────── 4 · DEFINICIÓN ────────────────────────────────
{
 "kicker": "Tema 1 · Definición",
 "title": "Definición KDIGO 2024",
 "citations": ["KDIGO 2024 CKD Guideline, Kidney Int 105(4S):S117-S314 — verbatim S125 (PDF oficial en council/)"],
 "body": """
<div class="card" style="border-left:8px solid #2E6DA4">
  <h3>Definición textual (KDIGO 2024)</h3>
  <p style="font-size:30px;line-height:1.5">«La ERC se define como <b>anormalidades de la estructura o función renal,
  presentes por un mínimo de <span class="hl">3 meses</span></b>, con implicaciones para la salud.»</p>
</div>
<div class="grid2" style="margin-top:20px">
  <div class="card">
    <h3>Marcadores de daño (≥1)</h3>
    <ul>
      <li><b>Albuminuria</b>: ACR ≥30 mg/g (≥3 mg/mmol)</li>
      <li>Alteraciones del <b>sedimento urinario</b></li>
      <li>Alteraciones <b>electrolíticas</b> por tubulopatías</li>
      <li>Anormalidades por <b>histología</b></li>
      <li>Anormalidades por <b>imagen</b></li>
      <li>Historia de <b>trasplante renal</b></li>
    </ul>
  </div>
  <div class="col">
    <div class="card">
      <h3>+ Criterio de cronicidad</h3>
      <ul>
        <li><b>TFGe &lt;60</b> mL/min/1.73 m² por ≥3 meses</li>
        <li>O CUALQUIER marcador de arriba ≥3 meses</li>
      </ul>
    </div>
    <div class="alert"><b>Trampa de examen:</b> TFG 45 + duración de 1 mes = <u>NO</u> es ERC todavía — repetir a los ≥3 meses antes de etiquetar.</div>
  </div>
</div>
""",
},
# ─────────────────────────── 5 · EPIDEMIOLOGÍA GLOBAL ──────────────────────
{
 "kicker": "Tema 3 · Epidemiología (1/2)",
 "title": "ERC a nivel global",
 "citations": ["KDIGO 2024, S120-S121 (GBD 2017: 700.5M, 9.1%, 1.2M muertes) · ASN/ERA/ISN 2021: >850M (citado en KDIGO 2024)"],
 "body": """
<div class="grid3">
  <div class="card" style="text-align:center">
    <p style="font-size:64px;font-weight:800;color:#1F3A5F;margin:6px 0">700.5 M</p>
    <p style="font-size:22px">personas con ERC en 2017<br>(prevalencia global <b>9.1%</b>, GBD)</p>
  </div>
  <div class="card" style="text-align:center">
    <p style="font-size:64px;font-weight:800;color:#B33A3A;margin:6px 0">1.2 M</p>
    <p style="font-size:22px">muertes por ERC al año<br>35.8 millones de DALYs</p>
  </div>
  <div class="card" style="text-align:center">
    <p style="font-size:64px;font-weight:800;color:#C96A1B;margin:6px 0">&gt;850 M</p>
    <p style="font-size:22px">con alguna enfermedad renal<br>(ASN/ERA/ISN 2021) — el doble que la diabetes (422M) y 20× el cáncer (42M)</p>
  </div>
</div>
<div class="card" style="margin-top:20px">
  <h3>La carga se concentra donde menos recursos hay</h3>
  <ul>
    <li>La mayor parte de la carga global se concentra en los <b>3 quintiles más pobres</b> de los países (KDIGO 2024, S121).</li>
    <li>Mucho más mortalidad temprana que discapacidad: la ERC <b>se reconoce tarde</b> — de ahí el valor del tamizaje.</li>
  </ul>
</div>
""",
},
# ─────────────────────────── 6 · EPIDEMIOLOGÍA MÉXICO ──────────────────────
{
 "kicker": "Tema 3 · Epidemiología (2/2) — nuestro país",
 "title": "México: una emergencia silenciosa",
 "citations": ["INEGI EDR 2023, comunicado 661/24 (PDF oficial; 15,929 = 8,870 H + 7,059 M; 78.4% crónica) · GBD 2021-MX, Salud Publica Mex 2023 (SciELO S0016-38132023000600501): 9,184.9/100,000"],
 "body": """
<div class="grid3">
  <div class="card" style="text-align:center;border-top:6px solid #B33A3A">
    <p style="font-size:58px;font-weight:800;color:#B33A3A;margin:6px 0">15,929</p>
    <p style="font-size:21.5px">defunciones por <b>insuficiencia renal</b> en 2023 (INEGI) — <b>10ª causa de muerte nacional</b>; entró al top-10 desde los 15 años</p>
  </div>
  <div class="card" style="text-align:center;border-top:6px solid #C96A1B">
    <p style="font-size:58px;font-weight:800;color:#C96A1B;margin:6px 0">78.4%</p>
    <p style="font-size:21.5px">de esas muertes fueron por insuficiencia renal <b>crónica</b> ≈ 12,500 muertes/año evitables con detección temprana</p>
  </div>
  <div class="card" style="text-align:center;border-top:6px solid #2E6DA4">
    <p style="font-size:58px;font-weight:800;color:#2E6DA4;margin:6px 0">9,185</p>
    <p style="font-size:21.5px">por 100,000 habitantes: <b>prevalencia estandarizada MX en GBD 2021</b> — carga sesgada a mortalidad prematura, no a discapacidad</p>
  </div>
</div>
<div class="card" style="margin-top:20px">
  <h3>Datos que definen el problema mexicano</h3>
  <ul>
    <li><b>1ª causa: nefropatía diabética</b> — la epidemia de DM2 satura la nefropatía (GBD-MX 2021).</li>
    <li>Acceso limitado a terapia de reemplazo renal → <b>más mortalidad en estados con mayor pobreza</b> (GBD-MX 2021).</li>
    <li>Existen formas <b>no tradicionales</b> (ERC de causas no diabéticas/hipertensivas clásicas; nefropatía mesoamericana en trabajadores agrícolas) — foco de investigación nacional.</li>
  </ul>
</div>
""",
},
# ─────────────────────────── 7 · FACTORES DE RIESGO ────────────────────────
{
 "kicker": "Tema 2 · Factores de riesgo",
 "title": "Quién desarrolla ERC",
 "citations": ["KDIGO 2024 S126-S130 · GPC IMSS-335 (Prevención, dx y tx de ERC) · StatPearls CKD (NBK442020)"],
 "body": """
<div class="grid2">
  <div class="card">
    <h3>Riesgo susceptible (no modificables / estructurales)</h3>
    <ul>
      <li><b>Diabetes mellitus</b> (tipo 1 y 2) — el factor dominante en México</li>
      <li><b>Hipertensión arterial</b></li>
      <li><b>Enfermedad cardiovascular</b> previa</li>
      <li><b>Historia familiar</b> de ERC</li>
      <li>Edad avanzada · <b>bajo peso al nacer</b> (menos nefronas)</li>
      <li>Ancestridad africana, hispana, asiática e indígena</li>
      <li>Riñón único o <b>masa nefronal reducida</b> (bajo peso al nacer, nefrectomía)</li>
    </ul>
  </div>
  <div class="card">
    <h3>Exposiciones que aceleran el daño</h3>
    <ul>
      <li><b>Nefrotóxicos</b>: AINEs, contraste yodado, ciertos antibióticos</li>
      <li><b>Proteinuria persistente</b> (es riesgo Y acelerador)</li>
      <li>Tabaquismo · obesidad · dislipidemia</li>
      <li>Obstrucción de la <b>vía urinaria</b> (reflujo, HPB, litiasis)</li>
      <li>Infecciones recurrentes · litiasis</li>
      <li>Deshidratación crónica / calor (ERC no tradicional)</li>
    </ul>
    <div class="pearl"><b>Pearl:</b> en consulta, la triada <b>DM2 + HTA + ACR alta</b> predice casi toda la ERC mexicana — tamízala.</div>
  </div>
</div>
""",
},
# ─────────────────────────── 8 · CLASIFICACIÓN (HEAT MAP) ──────────────────
{
 "kicker": "Tema 4 · Clasificación KDIGO",
 "title": "Clasificación CGA: causa, TFG, albuminuria",
 "citations": ["KDIGO 2024 S125-S126, heat map oficial (verificado c/ PDF: G1-G5 × A1-A3) — *sin ERC si no hay otros marcadores"],
 "body": heatmap_table() + """
<div class="good" style="margin-top:14px"><b>Cómo leerlo:</b> el pronóstico empeora en diagonal (abajo-derecha). Categorías <b>G1-G2 solo son ERC si existe otro marcador</b> (p. ej. albuminuria). El color define intensidad de seguimiento y tratamiento.</div>
""",
},
# ─────────────────────────── 9 · APLICAR EL HEAT MAP ───────────────────────
{
 "kicker": "Tema 4 · Clasificación aplicada",
 "title": "Usar el heat map en 3 pasos",
 "citations": ["Aplicación didáctica de KDIGO 2024 S125 (nomenclatura: causa + G + A)"],
 "body": """
<div class="flow">
  <div class="fs"><b>Paso 1 · Causa (C)</b><p>¿Diabetes? ¿HTA? ¿Glomerulopatía? ¿Obstrucción? — determina tratamiento específico</p></div>
  <div class="arrow">+</div>
  <div class="fs"><b>Paso 2 · Categoría G</b><p>TFGe con CKD-EPI 2021 → G1…G5</p></div>
  <div class="arrow">+</div>
  <div class="fs"><b>Paso 3 · Categoría A</b><p>ACR en muestra matutina → A1…A3</p></div>
  <div class="arrow">=</div>
  <div class="fs" style="border-color:#2E6DA4;background:#DCEAF7"><b>CGA + riesgo</b><p>Se reporta p. ej.: «ERC por DM2, G3aA3, muy alto riesgo»</p></div>
</div>
<div class="grid3" style="margin-top:20px">
  <div class="card"><h3 style="font-size:24px">TFG 85 · ACR 12</h3><p style="font-size:21px">G2A1 → sin ERC salvo otro marcador (ej. hematuria glomerular)</p></div>
  <div class="card"><h3 style="font-size:24px">TFG 52 · ACR 45</h3><p style="font-size:21px">G3aA2 → riesgo <b>alto</b>: referir valorar, RAAi</p></div>
  <div class="card"><h3 style="font-size:24px">TFG 28 · ACR 980</h3><p style="font-size:21px">G4A3 → riesgo <b>muy alto</b>: nefrología YA, preparar TRR</p></div>
</div>
""",
},
# ─────────────────────────── 10 · TAMIZAJE ─────────────────────────────────
{
 "kicker": "Tema 5 · Tamizaje",
 "title": "Tamizaje: a quién, con qué, cuándo",
 "citations": ["KDIGO Controversies Conference (Shlipak, Kidney Int 2021;99:34-47, PMID 33845065): TFGe + ACR como pruebas iniciales · KDIGO 2024 S129-S131 (initial testing, PDF verificado) · GPC IMSS-335: evaluar función renal al menos 1 vez/año en riesgo"],
 "body": """
<div class="grid2">
  <div class="card">
    <h3>¿A quién tamizar?</h3>
    <ul>
      <li><b>Diabetes</b> (todos, anual desde el diagnóstico)</li>
      <li><b>Hipertensión arterial</b></li>
      <li>Enfermedad <b>cardiovascular</b> establecida</li>
      <li><b>Historia familiar</b> de ERC avanzada</li>
      <li>Edad ≥60 con factores · ancestridad de alto riesgo</li>
      <li>Exposición a nefrotóxicos / riñón único</li>
    </ul>
  </div>
  <div class="col">
    <div class="card">
      <h3>¿Con qué? — 2 pruebas, 1 método</h3>
      <ul>
        <li><b>TFGe</b> (creatinina sérica + CKD-EPI 2021)</li>
        <li><b>ACR</b> en 1ª orina de la mañana <span class="hl">(mejor que tira reactiva: cuantifica)</span></li>
      </ul>
    </div>
    <div class="card">
      <h3>¿Cuándo repetir?</h3>
      <ul>
        <li>Anual si hay DM/HTA u otro factor de riesgo</li>
        <li>Si ACR ≥30 mg/g: <b>confirmar en 2 de 3 muestras</b> en 3-6 meses (ortostasis, ejercicio, infección lo alteran)</li>
      </ul>
    </div>
    <div class="good"><b>CKD-EPI 2021 (Inker, NEJM 385:1737-49):</b> ya sin coeficiente de raza — más equidad, misma exactitud.</div>
  </div>
</div>
""",
},
# ─────────────────────────── 11 · MEDIR BIEN TFG Y ACR ─────────────────────
{
 "kicker": "Tema 5 · Cómo medir bien",
 "title": "Errores que cuestan puntos (y pacientes)",
 "citations": ["KDIGO 2024 S129-S131: confirmatory testing, ACR en primera micción, confirmar 2 de 3 (PDF verificado)"],
 "body": """
<div class="grid2">
  <div class="card">
    <h3>TFGe — trampas de la creatinina</h3>
    <ul>
      <li>CKD-EPI 2021 es la <b>ecuación inicial</b>; si el resultado cambiará una decisión, <b>confirmar con cistatina C</b></li>
      <li><b>NO interpretable</b> en lesión renal aguda (la creatinina sube y baja día a día)</li>
      <li>Cuidado con: <b>masa muscular extrema</b>, amputaciones, dieta carnina, embarazo</li>
    </ul>
  </div>
  <div class="card">
    <h3>ACR — trampas de la muestra</h3>
    <ul>
      <li><b>Primera orina de la mañana</b> (evita sobreestimar por ortostasis)</li>
      <li>No medir con infección urinaria, menstruación o ejercicio intenso reciente</li>
      <li>ACR ≥30 mg/g → <b>confirmar en 2 de 3 muestras</b> en 3-6 meses = persistente</li>
      <li>Sospecha de glomerulopatía no diabética con ACR bajo → considerar PCR</li>
    </ul>
  </div>
</div>
<div class="flow" style="margin-top:18px">
  <div class="fs"><b>ACR ≥30 mg/g</b><p>1ª muestra positiva</p></div>
  <div class="arrow">→</div>
  <div class="fs"><b>Repetir 2 veces</b><p>en las siguientes 3-6 semanas</p></div>
  <div class="arrow">→</div>
  <div class="fs" style="background:#D9F2E5;border-color:#1E8C5A"><b>2 de 3 positivas</b><p>= albuminuria persistente → clasifica A2-A3</p></div>
</div>
<div class="pearl" style="margin-top:16px"><b>Pearl:</b> la tira reactiva positiva NO cuantifica — siempre solicita <b>ACR</b> con relación albumina/creatinina.</div>
""",
},
# ─────────────────────────── 12 · HISTORIA NATURAL ─────────────────────────
{
 "kicker": "Hilo conductor · Historia natural",
 "title": "Cómo progresa (y cómo se detecta la progresión)",
 "citations": ["Metas GPC IMSS-335 (tabla): caída de TFG <2 mL/min/año = control óptimo · KDIGO/ISN Policy Report 2023 + CKD nomenclature (Shlipak 2021): ≥5 mL/min/año = progresión rápida, FADIR DE RIESGO"],
 "body": """
<div class="tl">
  <div class="st" style="border-color:#1E8C5A;background:#D9F2E5"><b>G1</b><span>TFG normal<br>sin síntomas</span></div>
  <div class="st" style="border-color:#C9A40B;background:#FCF3CF"><b>G2</b><span>leve ↓<br>asintomático</span></div>
  <div class="st" style="border-color:#C96A1B;background:#FDE5CC"><b>G3a-G3b</b><span>moderada<br>complicaciones inician</span></div>
  <div class="st" style="border-color:#B33A3A;background:#F9D5D2"><b>G4</b><span>severa<br>preparar TRR</span></div>
  <div class="st" style="border-color:#8E2420;background:#F2B8B3"><b>G5</b><span>falla renal<br>diálisis/trasplante</span></div>
</div>
<div class="grid2" style="margin-top:20px">
  <div class="card">
    <h3>¿Cuándo decimos que "progresa"?</h3>
    <ul>
      <li><b>Caída sostenida ≥5 mL/min/1.73 m² por año</b> = progresión rápida (KDIGO/ISN Policy Report 2023)</li>
      <li>GPC IMSS-335 (metas): mantener caída <b>&lt;2 mL/min/año</b> = control óptimo</li>
      <li>Cambio a una <b>categoría G peor</b> con ACR estable/mayor (KDIGO 2024)</li>
    </ul>
  </div>
  <div class="card">
    <h3>Aceleradores a preguntar en TODA consulta</h3>
    <ul>
      <li>Albuminuria persistente · PA y A1c descontroladas</li>
      <li><b>AINEs de venta libre</b> (muy frecuente en México) · deshidratación</li>
      <li>Infecciones y obstrucción urinaria</li>
    </ul>
  </div>
</div>
<div class="alert" style="margin-top:16px"><b>Clave del examen:</b> la ERC es mayormente <b>asintomática hasta G4-G5</b> — esperar síntomas = diagnosticar tarde. Ese es el argumento del tamizaje.</div>
""",
},
# ─────────────────────────── 13 · COMPLICACIONES I ─────────────────────────
{
 "kicker": "Tema 6 · Complicaciones (1/2)",
 "title": "Cardiovascular y anemia",
 "citations": ["CKD-PC / early identification: Shlipak et al., Kidney Int 2021;99:34-47, PMID 33845065 · Manejo anemia: StatPearls CKD-Anemia (NBK499963) · KDIGO 2024 Ch.4"],
 "body": """
<div class="grid2">
  <div class="card" style="border-top:6px solid #B33A3A">
    <h3>❤️ El corazón paga primero</h3>
    <ul>
      <li>En estadios tempranos, <b>morir de enfermedad CV es más probable</b> que llegar a diálisis (CKD-PC)</li>
      <li>La ERC es <b>amplificadora de riesgo CV</b>: IC, IAM, ictus</li>
      <li>Hipervolemia crónica → <b>hipertrofia VI e IC</b></li>
      <li>La Albuminuria alta también daña el endotelio (aun con TFG normal)</li>
    </ul>
  </div>
  <div class="card" style="border-top:6px solid #C96A1B">
    <h3>🩸 Anemia renal (desde G3b)</h3>
    <ul>
      <li>El riñón enfermo produce <b>menos EPO</b> → anemia normocítica normocrómica</li>
      <li><b>Paso 1: repletar hierro</b> (ferritina/TSAT) antes de estimulantes</li>
      <li>Paso 2: <b>agentes estimulantes eritropoyéticos</b> (epoetina) o HIF-PHI (daprodustat, NEJM 2021)</li>
      <li>Meta Hb ~<b>10-11.5 g/dL</b> — no normalizar (riesgo trombótico)</li>
    </ul>
  </div>
</div>
<div class="pearl" style="margin-top:16px"><b>Pearl:</b> en la Sra. M. (Hb 11.8) ya hay que registrar la serie roja — la anemia empeora la IC y acelera la progresión.</div>
""",
},
# ─────────────────────────── 14 · COMPLICACIONES II ────────────────────────
{
 "kicker": "Tema 6 · Complicaciones (2/2)",
 "title": "Mineral-hueso, acidosis, potasio y volumen",
 "citations": ["KDIGO 2024 Ch.4 (manejo de complicaciones; mantener HCO3 ≥22; S129-S150) · StatPearls CKD (NBK442020)"],
 "body": """
<div class="grid2">
  <div class="card">
    <h3>🦴 Enfermedad mineral ósea (MOC)</h3>
    <ul>
      <li>Fosfato ↑ · calcio ↓ · <b>PTH ↑</b> (HPT secundaria) → osteodistrofia</li>
      <li>Restringir fosfato dietético → <b>quelantes</b> → vitamina D activa</li>
    </ul>
  </div>
  <div class="card">
    <h3>🧪 Acidosis metabólica</h3>
    <ul>
      <li>HCO₃⁻ <22 mEq/L desde G3b-G4</li>
      <li><b>Bicarbonato oral</b> para mantener ≥22 — la acidosis acelera pérdida muscular y progresión</li>
    </ul>
  </div>
  <div class="card">
    <h3>⚡ Hiperkalemia</h3>
    <ul>
      <li>Limita el uso óptimo de RAAi/finerenona</li>
      <li>Manejo: dieta, diuréticos, <b>quelantes de K⁺</b> (patiromer, SZC) para no suspender el neuroprotector</li>
    </ul>
  </div>
  <div class="card">
    <h3>💧 Volumen y sodio</h3>
    <ul>
      <li>Restricción de <b>sal ~2 g Na/día</b> (≈5 g de sal de mesa)</li>
      <li>Edema/hipervolemia → diuréticos de asa</li>
    </ul>
  </div>
</div>
<div class="alert" style="margin-top:16px"><b>Por qué importan:</b> ninguna da síntomas tempranos — se detectan con el <b>laboratorio programado</b>, no con la queja del paciente.</div>
""",
},
# ─────────────────────────── 15 · PREVENCIÓN ───────────────────────────────
{
 "kicker": "Tema 7 · Prevención",
 "title": "Prevenir antes de que exista (y de que avance)",
 "citations": ["GPC IMSS-335 (prevención en atención primaria) · KDIGO 2024 Ch.3 (lifestyle: Na, peso, ejercicio)"],
 "body": """
<div class="grid2">
  <div class="card">
    <h3>Prevención primaria — atacar las causas</h3>
    <ul>
      <li><b>Diabetes</b>: control glucémico individualizado (A1c ~7% en la mayoría)</li>
      <li><b>HTA</b>: meta &lt;130/80 con medidas + fármacos</li>
      <li><b>Estilo de vida</b>: peso, ejercicio 150 min/sem, suspensión de tabaco</li>
      <li><b>Evitar nefrotóxicos</b>: AINEs, "remedios" no prescritos, contraste evitable</li>
      <li>Hidratación normal — <b>no hay evidencia de sobre-hidratarse</b> para "limpiar el riñón"</li>
    </ul>
  </div>
  <div class="col">
    <div class="card">
      <h3>Prevención secundaria — el tamizaje ES prevención</h3>
      <ul>
        <li>TFGe + ACR <b>anual</b> en todo paciente con DM/HTA (KDIGO 2024 + GPC IMSS-335: al menos 1 vez/año)</li>
        <li>Detectar G2-G3 con A2 hoy = evitar G4-G5 con TRR en 10 años</li>
      </ul>
    </div>
    <div class="good"><b>El argumento mexicano:</b> el 78.4% de las muertes renales 2023 fueron por insuficiencia renal <b>crónica</b> — es decir, hubo años para detectarla (INEGI).</div>
  </div>
</div>
""",
},
# ─────────────────────────── 16 · FRENO A LA PROGRESIÓN ────────────────────
{
 "kicker": "Tema 8 · Frenar la progresión — arsenal 2024",
 "title": "4 ensayos que cambiaron la historia natural",
 "citations": ["DAPA-CKD: Heerspink, NEJM 2020;383:1436-1446 (PMID 32970396) · EMPA-KIDNEY: NEJM 2023;388:117-127 (PMID 36331190) · FIDELIO-DKD: Bakris, NEJM 2020;383:2219-2229 (PMID 33264825) · FIGARO-DKD: Pitt, NEJM 2021;385:2252-2263 (PMID 34449181) — HRs verificados con abstracts PubMed"],
 "body": """
<table>
  <tr><th>Intervención</th><th>Evidencia (HR, IC 95%)</th><th>Notas clave</th></tr>
  <tr><td><b>IECA / ARA II</b><br>hasta dosis máxima tolerada</td><td>estándar neuroprotector desde hace &gt;20 años ↓ proteinuria</td><td>revisar K⁺ y creatinina en 2-4 semanas</td></tr>
  <tr><td><b>SGLT2i</b><br>(dapagliflozina, empagliflozina)</td><td>DAPA-CKD <b>HR 0.61</b> (0.51-0.72) · EMPA-KIDNEY <b>HR 0.72</b> (0.64-0.82), n=6,609</td><td>beneficio <b>con y sin diabetes</b>; también ↓ hospitalización (HR 0.86)</td></tr>
  <tr><td><b>Finerenona</b><br>(ns-MRA)</td><td>FIDELIO-DKD <b>HR 0.82</b> (0.73-0.93) · FIGARO-DKD (outcome CV) <b>HR 0.87</b> (0.76-0.98)</td><td>ERC + DM2; vigilar K⁺; ↓ hospitalización por IC (HR 0.71)</td></tr>
  <tr><td><b>Metas y lavado</b></td><td>PA sistólica ~<b>120</b> (medición estandarizada) · A1c individualizada</td><td>suspender AINEs; ajustar dosis por TFG</td></tr>
</table>
<div class="grid2" style="margin-top:18px">
  <div class="good"><b>Traducción (DAPA-CKD):</b> evento primario en 9.2% vs 14.5% (placebo) a 2.4 años = <b>reducción de riesgo relativo 39%</b>.</div>
  <div class="alert"><b>NO combinar</b> IECA + ARA II (hiperkalemia/IRA — VA NEPHRON-D, Fried, NEJM 2013;369:1892-903). Los SGLT2i no sustituyen al RAAi: se SUMAN.</div>
</div>
""",
},
# ─────────────────────────── 17 · EDUCAR, MONITOREAR, REFERIR ──────────────
{
 "kicker": "Tema 8 · Cierre del manejo",
 "title": "Educar, monitorear y referir a tiempo",
 "citations": ["Criterios de referido: GPC IMSS-335 + KDIGO 2024 Ch.5 (early referral: Shlipak, Kidney Int 99:34-47; timely referral retrasa progresión, PDF verificado)"],
 "body": """
<div class="grid2">
  <div class="card">
    <h3>Educación y autocuidado</h3>
    <ul>
      <li><b>Reglas de días enfermos</b>: con vómito/diarrea → suspender SGLT2i y diuréticos temporalmente</li>
      <li>Adherencia farmacológica y plan de automonitoreo (PA, glucosa)</li>
      <li><b>Vacunas</b>: hepatitis B (antes de diálisis), influenza anual, neumococo, COVID-19</li>
    </ul>
  </div>
  <div class="card" style="border:2px solid #B33A3A">
    <h3>🚩 Referir a nefrología SI…</h3>
    <ul>
      <li><b>TFGe &lt;30</b> (G4-G5)</li>
      <li><b>ACR ≥300 mg/g</b> persistente (A3)</li>
      <li>Progresión rápida sostenida (<b>≥5 mL/min/año</b>, KDIGO/ISN 2023)</li>
      <li>Hematuria glomerular persistente o sospecha de glomerulopatía</li>
      <li>HTA refractaria a ≥3 fármacos · ERC hereditaria</li>
    </ul>
  </div>
</div>
<div class="pearl" style="margin-top:16px"><b>El costo del referir tarde:</b> iniciar diálisis en emergencia, sin fístula previa y con peor supervivencia — "Timely referral to outpatient nephrology care slows progression and reduces treatment costs" (KDIGO 2024, evidencia citada en el propio capítulo 5).</div>
""",
},
# ─────────────────────────── 18 · CIERRE — SRA. M. ─────────────────────────
{
 "kicker": "Cierre — regresamos al caso",
 "title": "La Sra. M., clasificada y con plan",
 "citations": ["Síntesis didáctica del equipo con KDIGO 2024 + ensayos citados en slides 4-17"],
 "body": """
<div class="grid2">
  <div class="card" style="border-top:6px solid #8E2420">
    <h3>Paso 1 · Clasificar</h3>
    <ul>
      <li><b>C</b>: nefropatía diabética (DM2 12 años)</li>
      <li><b>G</b>: TFGe 48 → <b>G3a</b></li>
      <li><b>A</b>: ACR 450 mg/g → <b>A3</b></li>
      <li>Heat map: G3a × A3 = <b>riesgo MUY ALTO</b> 🟥</li>
      <li>Y sí: cumple definición (2 marcadores + duración confirmada ≥3 meses)</li>
    </ul>
  </div>
  <div class="card" style="border-top:6px solid #1E8C5A">
    <h3>Paso 2 · Plan de hoy</h3>
    <ul>
      <li><b>Iniciar IECA</b> (o ARA II) + <b>SGLT2i</b></li>
      <li>Metas: PA &lt;130 (ideal ~120 sistólica) · A1c individualizada</li>
      <li>Estatina · revisar Hb/hierro · K⁺ y creatinina en 2-4 semanas</li>
      <li>Educación (días enfermos, no AINEs) y vacunas</li>
      <li><b>Referir a nefrología</b>: A3 + riesgo muy alto</li>
    </ul>
  </div>
</div>
<div class="pearl" style="margin-top:16px"><b>Mensaje final:</b> la misma consulta de "revisión de diabetes" que no detecta nada hoy es la que llena las estadísticas de INEGI; la que pide <b>TFGe + ACR</b> puede cambiar el final de esta historia.</div>
""",
},
# ─────────────────────────── 19 · CONCLUSIONES ─────────────────────────────
{
 "kicker": "Conclusiones",
 "title": "5 mensajes para llevarse (y para el examen)",
 "citations": ["Fuentes completas: KDIGO 2024 (Levin, PMID 38519239) · INEGI EDR 2023 · GBD 2021-MX · DAPA-CKD 32970396 · EMPA-KIDNEY 36331190 · FIDELIO 33264825 · FIGARO 34449181 · CKD-EPI 2021: Inker 34554658 · GPC IMSS-335 · Naegle PLoS 2021"],
 "body": """
<div class="grid2">
  <div class="card">
    <h3>Lo esencial</h3>
    <ul>
      <li><b>1 · Definir</b> = marcador renal + <b>≥3 meses</b> (KDIGO 2024) — no "creatinina alta"</li>
      <li><b>2 · Clasificar</b> en CGA y leer el <b>heat map</b>: el riesgo manda el seguimiento</li>
      <li><b>3 · Tamizar</b> TFGe + ACR anual en DM/HTA — barato, alta ganancia</li>
      <li><b>4 · México</b>: 15,929 muertes en 2023 (10ª causa), 78.4% crónicas — se detecta tarde</li>
      <li><b>5 · Hoy sí se frena</b>: RAAi + SGLT2i + finerenona (HR 0.61-0.87) + metas</li>
    </ul>
  </div>
  <div class="col">
    <div class="card" style="text-align:center;display:flex;flex-direction:column;justify-content:center;gap:8px">
      <p style="font-size:40px">🫘</p>
      <p style="font-size:30px;font-weight:700;color:#1F3A5F">Gracias</p>
      <p style="font-size:22px;color:#5D6D7E">Equipo 5 · Kath · Mel · Fer · Cristian</p>
      <p style="font-size:19px;color:#5D6D7E">¿Preguntas?</p>
    </div>
    <div class="good"><b>Extra para repaso:</b> este deck, su dossier de evidencia y las referencias verificadas están en el repo del curso.</div>
  </div>
</div>
""",
},
]

META = {"title": "Enfermedad Renal Crónica — Equipo 5 · Nefrología Unidad 5"}
