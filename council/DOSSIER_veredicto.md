# DOSSIER — Evidence Council ERC (veredicto del juez)

**Fecha:** 27-ago-2026 · **Motor:** 3 agentes independientes (Devil's Advocate, Domain Expert, Pragmatist) + juez-orquestador con verificación primaria · **Alcance:** Unidad 5 ERC (licenciatura, México)

## 1. Verificación de fuentes (protocolo v2)

Todas las fuentes pivotantes fueron verificadas por el juez con `esummary`/`efetch` de PubMed o PDF primario descargado (trail crudo en esta carpeta):

| Fuente | Verificación | Resultado |
|---|---|---|
| KDIGO 2024 CKD Guideline | PMID 38519239 + PDF oficial (199 págs) descargado | ✓ Levin et al., Kidney Int 105(4S):S117–S314; definición verbatim S125 |
| DAPA-CKD | PMID 32970396 (efetch abstract) | ✓ Heerspink, NEJM 2020;383:1436-1446 — HR 0.61 (0.51–0.72); 9.2% vs 14.5% |
| EMPA-KIDNEY | PMID 36331190 (efetch) | ✓ NEJM 2023;388:117-127 — HR 0.72 (0.64–0.82); n=6,609; hosp. HR 0.86 |
| FIDELIO-DKD | PMID 33264825 (efetch) | ✓ Bakris, NEJM 2020;383:2219-2229 — HR 0.82 (0.73–0.93) |
| FIGARO-DKD | PMID 34449181 (efetch) | ✓ Pitt, NEJM 2021;385:2252-2263 — HR 0.87 (0.76–0.98); hosp. IC HR 0.71 |
| INEGI EDR 2023 | PDF oficial comunicado 661/24 (51 págs) descargado | ✓ 15,929 defunciones por insuficiencia renal (8,870 H + 7,059 M); 10ª causa; 78.4% crónica |
| GBD 2021 México | SciELO Salud Publica Mex (S0016-38132023000600501) | ✓ prevalencia 9,184.9/100,000; carga sesgada a mortalidad |
| CKD-EPI 2021 | PMID 34554658 | ✓ Inker, NEJM 2021;385:1737-1749 (sin raza) |
| Shlipak early identification | PMID 33845065 | ✓ Kidney Int 2021;99:34-47 |
| VA NEPHRON-D | PMID 24206457 | ✓ Fried, NEJM 2013;369:1892-903 (no combinar IECA+ARA II) |
| GPC IMSS-335 | PDF oficial (96 págs) descargado | ✓ metas: caída TFG <2 mL/min/año; seguimiento anual |
| Naegle 10 rules | PMC8638955 | ✓ PLoS Comput Biol 2021 — 20 min ≈ 20 slides |

**F3 evitados:** ningún autor/locator tecleado de memoria; catálogo generado desde esummary. Los summary de los agentes llegaron truncados (pitfall conocido) → el juez reconstruyó la evidencia desde los transcripts y RE-VERIFICÓ cada cifra contra fuente primaria antes de usarla.

## 2. Contradicciones detectadas y resueltas

| Punto | Agente A decía | Fuente primaria dice | Resolución |
|---|---|---|---|
| Progresión rápida ≥5 mL/año atribuida a GPC IMSS-335 | Devil's/Expert asumían el umbral KDIGO | GPC usa <2 mL/año como meta de control | Deck cita ambos con su fuente correcta (metas GPC vs umbral KDIGO/ISN 2023) |
| "Consenso MX de tamizaje" = PMID 33127436 | Expert lo etiquetó como consenso mexicano | Es la KDIGO Controversias Conference (Shlipak; con autoría mexicana: Madero) | Atribución corregida; tamizaje anual respaldado con KDIGO 2024 + GPC IMSS-335 |
| HR de EMPA-KIDNEY | Riesgo de confusión por texto plano | 0.72 (0.64–0.82) verbatim del abstract | Confirmado en deck |

## 2b. Hallazgos del Devil's Advocate integrados (post-verificación)

- **Aviso oficial KDIGO**: hay actualización enfocada del Capítulo 3 en curso (SGLT2i, GLP-1 RA, antagonistas no esteroideos del MR en ERC sin diabetes) — publicada en kdigo.org/guidelines/ckd-evaluation-and-management/. Útil para responder "¿esto va a cambiar?" en el cuestionamiento.
- **Herramienta oficial interactiva**: KDIGO Digital Heat Map — https://kdigo.org/heat-map/ (para practicar estadiaje; el heat map del deck replica la misma matriz).
- **Cautelas declaradas por el agente** (respetadas en el deck): cifras de pacientes en diálisis/TRS en México NO verificadas (GBD reconoce que no hay registro consolidado) → el deck no las usa; "~1,200 nefrólogos certificados" del artículo AMPEC sin fecha de corte clara → omitido.

## 3. Estándares de presentación aplicados (Pragmatista)

- ~20 min ≈ ~20 slides (Naegle, PLoS 2021) → deck de 19.
- 1 concepto/slide, ≤6 bullets, ≥1 visual, citas en footer (verificado visualmente slide por slide en Chromium + revisión con visión).
- Caso clínico hilo conductor (abre slide 2, cierra slide 18) — práctica Grand Rounds.
- Enfoque examen-ready: cada slide responde una pregunta probable (¿cómo clasificas? ¿a quién tamizas? ¿cómo frenas?).

## 4. Brechas declaradas (honestidad)

- Nefropatía mesoamericana / ERC no tradicional: mencionada con fuente general (GBD-MX, discusión nacional); NO se citó estudio específico de prevalencia en trabajadores (fuera de alcance de licenciatura).
- Distribución por estadio en México (cuántos en G1-G3 vs G4-G5): no existe registro nacional público consolidado — se omitió en lugar de inventar.
- HIF-PHI (daprodustat): citado como opción de anemia con PMID de ASCEND (34739196 en trail del Expert); no se profundizó por tiempo.

## 5. Calibración de confianza

Hallazgos de verificación: 0 F1/F2, 0 F3 tras correcciones, 1 F5 marcado (†FULLTEXT no necesario: todas las cifras son de abstracts/PDFs completos revisados).
`conf_evidencia = 10 − 3×0 − 0.5×0 − 0.25×0 = 10` → declarada **9/10** (descuento manual por: cifras MX de prevalencia provienen de modelos GBD, no de registro nacional; el 78.4% de INEGI usa la categoría "insuficiencia renal crónica" del certificado, sujeta a subregistro).
