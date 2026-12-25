# Leucemia linfocítica crónica (LLC)

!!! info "Ficha de la página"
    **Última revisión:** 2026-11-11 · **Estado:** *borrador piloto* · **Fuentes base:** iwCLL 2018 [6], guía ESMO 2020 [7] y su actualización intermedia 2024 [8], ensayos AMPLIFY [9] y CLL14 [10][11].

!!! warning "Alcance de la verificación en esta versión"
    Salvo las indicaciones de tratamiento de iwCLL 2018 (sección 3, texto completo), se verificaron en PubMed los **resúmenes y metadatos** de las guías iwCLL 2018 y ESMO (2020 y actualización 2024) y los resultados de AMPLIFY y CLL14. **El resto del texto de las guías no fue revisado**, por lo que el algoritmo es un **borrador docente** y los ítems **[PV]** deben validarse contra esos documentos antes de usar la página como referencia clínica.

## Apunte visual

![Apunte visual: LLC: cuándo y cómo tratar](../img/apuntes/llc-1-tratamiento.png){ width="660" }

[Descargar en PNG](../img/apuntes/llc-1-tratamiento.png){ download }

![Apunte visual: venetoclax en LLC, seguridad](../img/apuntes/llc-2-venetoclax.png){ width="660" }

[Descargar en PNG](../img/apuntes/llc-2-venetoclax.png){ download }

## 1. Resumen rápido

- El tratamiento de primera línea se organiza hoy alrededor de **terapias dirigidas**: inhibidores de **BTK** (continuos) e **inhibidores de BCL2** (venetoclax) en esquemas de **duración fija** [8] **[V-RS]**.
- Con **venetoclax-obinutuzumab (CLL14)** se mantiene a 6 años una **PFS mediana de 76,2 vs 36,4 meses** frente a clorambucilo-obinutuzumab (HR 0,40) [10] **[V-RS]**.
- Con **acalabrutinib-venetoclax ± obinutuzumab (AMPLIFY)**, la PFS a 36 meses fue **76,5 % / 83,1 %** frente a **66,5 %** con quimioinmunoterapia, en pacientes **sin del(17p) ni mutación TP53** [9] **[V-RS]**.
- **del(17p)/TP53 y IGHV no mutado** son los marcadores que más condicionan la elección y el pronóstico [9][10] **[V-RS]**.

## 2. Diagnóstico y estudio basal

La guía iwCLL 2018 actualiza diagnóstico, indicaciones de tratamiento, criterios de respuesta y manejo de soporte, e incorpora pruebas genéticas pronósticas y MRD [6] **[V-RS]**.

| Componente | Contenido | Verificación |
|---|---|---|
| Inmunofenotipo y morfología | Linfocitosis B clonal con fenotipo característico | Existencia del criterio: [6] **[V-RS]** · valores precisos: **[PV]** |
| Estudio genético previo a tratar | **FISH (del 17p, del 11q, +12, del 13q)**, **mutación TP53**, **estado IGHV** | [6] **[V-RS]** (genética pronóstica) · detalle de la lista: **[PV]** |
| Estadificación clínica | Rai / Binet | **[PV]** |
| Comorbilidades y estado funcional | Determinan fitness y elección del esquema | **[PV]** |
| Serologías virales | VHB, VHC, VIH y otras; profilaxis según riesgo | [6] **[V-RS]** (recomendaciones de evaluación y profilaxis de infecciones virales) |

### Pronóstico: CLL-IPI

El **CLL-IPI** es un índice pronóstico internacional que integra los principales parámetros clínicos y biológicos, construido con datos individuales de ensayos [13] **[V-RS]**. La lista exacta de variables y los puntos de corte deben consignarse tras revisar su texto completo **[PV]**.

## 3. ¿Cuándo tratar? (criterios iwCLL 2018)

Basta **uno** de los siguientes criterios de enfermedad activa [6] **[V-TF]**:

1. **Insuficiencia medular progresiva:** aparición o empeoramiento de anemia o trombocitopenia (en general Hb <10 g/dl o plaquetas <100 ×10⁹/l). Una trombocitopenia <100 ×10⁹/l estable no obliga a tratar.
2. **Esplenomegalia** masiva (≥6 cm bajo el reborde costal), progresiva o sintomática.
3. **Adenopatías** masivas (≥10 cm de diámetro mayor), progresivas o sintomáticas.
4. **Linfocitosis progresiva:** aumento ≥50 % en 2 meses o tiempo de duplicación <6 meses (descartar otras causas, como infección o corticoides).
5. **Anemia o trombocitopenia autoinmune** con mala respuesta a corticoides.
6. **Compromiso extranodal** sintomático o funcional (piel, riñón, pulmón, columna).
7. **Síntomas constitucionales:** baja de peso involuntaria ≥10 % en 6 meses; fatiga significativa (ECOG ≥2); fiebre ≥38 °C por 2 semanas o más sin infección; sudoración nocturna ≥1 mes sin infección.

No son indicación por sí solos la hipogammaglobulinemia, la paraproteína ni el recuento absoluto de linfocitos [6] **[V-TF]**.

Sin criterios de enfermedad activa: **observación** (vigilar y esperar).

## 4. Algoritmo de primera línea (borrador docente)

```mermaid
flowchart TD
    A["Diagnóstico de LLC / linfoma linfocítico de células pequeñas"] --> B{"¿Cumple criterios iwCLL<br/>de enfermedad activa?"}
    B -- "No" --> C["Observación<br/>control clínico y hemograma periódicos"]
    B -- "Sí" --> D["Antes de tratar:<br/>FISH (del 17p), mutación TP53, estado IGHV,<br/>comorbilidades, serologías virales"]
    D --> E{"¿del(17p) o<br/>mutación TP53?"}
    E -- "Sí" --> F["Terapia dirigida<br/>BTKi continuo<br/>(AMPLIFY excluyó estos pacientes)"]
    E -- "No" --> G{"¿Duración fija viable<br/>y sin contraindicación a venetoclax?"}
    G -- "Sí" --> H["Duración fija con venetoclax<br/>• Ven-Obi (CLL14)<br/>• Acalabrutinib-Ven ± Obi (AMPLIFY)<br/>• Ibrutinib-Ven (ESMO 2024)"]
    G -- "No" --> I["BTKi continuo<br/>acalabrutinib / zanubrutinib / ibrutinib"]
    H --> J["Respuesta (iwCLL 2018) y MRD"]
    I --> J
    F --> J
    J --> K["Seguimiento; si hay recaída<br/>reevaluar FISH/TP53 y elegir según terapia previa"]
```

??? info "Estado de verificación de cada nodo"
    | Nodo | Respaldo | Estado |
    |---|---|---|
    | Terapias dirigidas y duración fija como eje de primera línea | ESMO 2024 (palabras clave: BCL2, BTK, ibrutinib-venetoclax, terapia dirigida de tiempo limitado) [8] | **[V-RS]** |
    | Ven-Obi duración fija | CLL14 [10][11] | **[V-RS]** |
    | Acalabrutinib-Ven ± Obi en pacientes sin del(17p)/TP53 | AMPLIFY [9] | **[V-RS]** |
    | BTKi continuo en del(17p)/TP53 | Práctica estándar; pendiente de contrastar con el texto de ESMO 2024 [8] | **[PV]** |
    | Elegibilidad para duración fija, riesgo de síndrome de lisis tumoral | Pendiente | **[PV]** |
    | Observación en enfermedad no activa | iwCLL 2018 [6] | **[PV]** (texto completo) |

## 5. Esquemas, calendario y dosis

!!! danger "Venetoclax se toma con una comida"
    En ayunas la exposición es varias veces menor. Pasar de tomarlo en ayunas a tomarlo con comida la aumenta bruscamente: hacerlo con control clínico y de laboratorio por el riesgo de lisis tumoral [17].

| Esquema | Calendario / dosis | Verificación |
|---|---|---|
| **Venetoclax-obinutuzumab (CLL14)** | **6 ciclos** de obinutuzumab y **12 ciclos** de venetoclax (en total 12 meses de tratamiento) | [10] **[V-RS]** |
| — escalada de venetoclax (estándar, 5 semanas) | Semana 1: **20 mg**; 2: **50 mg**; 3: **100 mg**; 4: **200 mg**; 5: **400 mg**, luego **400 mg/día** (por la mañana, con una comida) | [17] ficha técnica UE |
| — obinutuzumab (esquema con venetoclax) | Ciclo 1: **100 mg** día 1, **900 mg** día 1 o 2, **1.000 mg** días 8 y 15; luego **1.000 mg** día 1 de cada ciclo hasta 6 ciclos. Escalada de venetoclax del día 22 del ciclo 1 al día 28 del ciclo 2; **400 mg/día** desde el ciclo 3 hasta el ciclo 12 | [17] ficha técnica UE |
| **Ibrutinib-venetoclax** | Ibrutinib **420 mg/día** en monoterapia 3 ciclos; venetoclax desde el día 1 del ciclo 4 con escalada estándar; ambos hasta el último día del ciclo 15 | [17] ficha técnica UE · estudio primario (CLL13/GLOW/FLAIR): **[PV]** |
| **Acalabrutinib-venetoclax (AV) – AMPLIFY** | Acalabrutinib **ciclos 1–14**; venetoclax **ciclos 3–14** | [9] **[V-RS]** |
| **AV + obinutuzumab (AVO) – AMPLIFY** | Igual que AV + obinutuzumab **ciclos 2–7** | [9] **[V-RS]** |
| — acalabrutinib ± obinutuzumab + venetoclax (ficha de venetoclax) | Acalabrutinib **100 mg c/12 h** ciclos 1–14 (28 días); escalada de venetoclax desde el día 1 del ciclo 3, luego 400 mg/día hasta el final del ciclo 14 | [17] ficha técnica UE |
| — dosis en el estudio fase 2 previo | Acalabrutinib **100 mg c/12 h**; venetoclax con escalada acelerada **20 mg día 1 hasta 400 mg al día 22**, luego **400 mg/día**; obinutuzumab 100 mg (C2D1), 900 mg (C2D2), 1.000 mg (C2D8 y C2D15) y 1.000 mg día 1 de los ciclos 3–7; ciclos de 28 días | [12] **[V-RS]** (esquema de un estudio de fase 2 con escalada acelerada; **no** es la escalada estándar de ficha técnica) |
| **Quimioinmunoterapia** (FCR o BR) | Comparador en AMPLIFY (ciclos 1–6) | [9] **[V-RS]** · dosis: **[PV]** |
| **BTKi continuo** | Acalabrutinib 100 mg c/12 h (dosis del fase 2) · zanubrutinib e ibrutinib: dosis **[PV]** | Acalabrutinib: [12] **[V-RS]** |
| **Ibrutinib-rituximab (FLAIR)** | Ibrutinib hasta 6 años + rituximab, frente a FCR por 6 ciclos | [15] **[V-RS]** · dosis: **[PV]** |

!!! note "Ficha técnica"
    Toda dosis marcada **[PV]** debe confirmarse con la ficha técnica local vigente (ISP/Chile) y el protocolo institucional. La **escalada de venetoclax y la profilaxis del síndrome de lisis tumoral** requieren un protocolo explícito antes de usar la página como guía de prescripción.

## 6. Resultados de los ensayos principales

### AMPLIFY (primera línea, pacientes sin del(17p)/TP53)

| Indicador [9] **[V-RS]** | AV | AVO | Quimioinmunoterapia |
|---|---|---|---|
| Pacientes aleatorizados | 291 | 286 | 290 (143 FCR · 147 BR) |
| **PFS estimada a 36 meses** | **76,5 %** | **83,1 %** | **66,5 %** |
| HR de progresión o muerte vs QIT | **0,65** (IC95 % 0,49–0,87; p = 0,004) | p < 0,001 | — |
| Sobrevida global estimada a 36 m | 94,1 % | 87,7 % | 85,9 % |
| Neutropenia grado ≥3 | 32,3 % | 46,1 % | 43,2 % |
| Muertes por COVID-19 (n) | 10 | 25 | 21 |

Características: mediana de edad 61 años (26–86), 64,5 % hombres, 58,6 % con IGHV no mutado, seguimiento mediano 40,8 meses [9] **[V-RS]**.

**Lectura crítica:** el objetivo primario fue AV vs QIT; el beneficio de PFS es claro, pero la comparación de sobrevida global no es concluyente en el seguimiento disponible, y las muertes por COVID-19 pesan en los brazos con obinutuzumab. No hay datos en del(17p)/TP53 por exclusión de diseño [9].

### CLL14 (pacientes con comorbilidades)

| Indicador [10] **[V-RS]** | Ven-Obi (n = 216) | Clb-Obi (n = 216) |
|---|---|---|
| PFS mediana (seguimiento 76,4 meses) | **76,2 meses** | 36,4 meses |
| HR PFS | **0,40** (IC95 % 0,31–0,52) | — |
| TTNT a 6 años | 65,2 % | 37,1 % |
| Sobrevida global a 6 años | 78,7 % | 69,2 % (HR 0,69; IC95 % 0,48–1,01; p = 0,052) |
| Factores independientes de menor PFS con Ven-Obi | del(17p), IGHV no mutado, adenopatía ≥5 cm | — |

A 5 años (seguimiento 65,4 meses) el HR de PFS fue 0,35 (IC95 % 0,26–0,46) [11] **[V-RS]**.

## 7. Toxicidad y soporte

| Tema | Contenido | Verificación |
|---|---|---|
| Neutropenia | Frecuente con regímenes con venetoclax/obinutuzumab (grado ≥3 en 32–46 % en AMPLIFY) | [9] **[V-RS]** |
| Infecciones virales | Evaluar y planificar profilaxis viral durante el manejo | [6] **[V-RS]** |
| COVID-19 | Contribuyó a la mortalidad en AMPLIFY | [9] **[V-RS]** |
| BTKi de segunda generación | Zanubrutinib: menor fibrilación auricular y sangrado mayor que ibrutinib en estudios comparativos; SEQUOIA: mejor PFS que bendamustina-rituximab | [14] **[V-RS]** (revisión) |
| Síndrome de lisis tumoral con venetoclax | Ver subsección siguiente | [17] ficha técnica UE |
| Profilaxis antimicrobiana (VHB, *Pneumocystis*, herpes) | Según riesgo y esquema | **[PV]** |
| Interacciones de venetoclax | Inhibidores potentes de CYP3A: contraindicados al inicio y durante la escalada en LLC; después, reducir venetoclax a ≤100 mg. Inhibidores moderados: evitar en escalada, reducir ≥50 %. Evitar inductores de CYP3A (hierba de San Juan contraindicada), pomelo, naranja amarga y carambola | [17] ficha técnica UE |
| Interacciones de BTKi y anticoagulantes/antiagregantes | Revisar antes de iniciar | **[PV]** |
| Insuficiencia renal/hepática (venetoclax) | Renal: sin ajuste de dosis, pero ClCr <80 ml/min exige profilaxis y seguimiento más intensivos; ClCr 15–<30 o diálisis solo si el beneficio supera el riesgo. Hepática grave: reducir ≥50 % | [17] ficha técnica UE |

### Síndrome de lisis tumoral con venetoclax (ficha técnica UE) [17]

| Carga tumoral | Criterio | Medidas |
|---|---|---|
| **Baja** | Todos los ganglios <5 cm **y** RAL <25 ×10⁹/l | Hidratación oral 1,5–2 l, alopurinol, ambulatorio |
| **Media** | Algún ganglio 5–<10 cm **o** RAL ≥25 ×10⁹/l | Hidratación oral ± intravenosa, alopurinol; considerar hospitalizar la primera dosis de 20 y 50 mg si ClCr <80 ml/min |
| **Alta** | Algún ganglio ≥10 cm **o** RAL ≥25 ×10⁹/l con algún ganglio ≥5 cm | Hidratación oral e intravenosa (150–200 ml/h), alopurinol, considerar rasburicasa si ácido úrico elevado; **hospitalizar** para las dosis de 20 y 50 mg |

- Iniciar hidratación 2 días antes de la primera dosis y mantenerla en cada incremento; iniciar alopurinol/inhibidor de xantina oxidasa 2–3 días antes.
- Laboratorio (K, ácido úrico, P, Ca, creatinina): en alta carga hospitalizada, antes de la dosis y a las 4, 8, 12 y 24 h de las dosis de 20 y 50 mg; ambulatorio, antes, a las 6–8 h y a las 24 h; en incrementos posteriores, antes, 6–8 h y 24 h si persiste el riesgo.
- Fuente: ficha técnica europea; verificar contra la ficha ISP Chile y el protocolo institucional **[PV]** para su uso local.

## 8. Respuesta y enfermedad residual medible (MRD)

iwCLL 2018 incorporó criterios de respuesta revisados y uso de MRD en la evaluación clínica [6] **[V-RS]**. El significado clínico de RC/RP y el valor relativo de la MRD se discuten en [16] **[V-RS]**. En AMPLIFY y en el fase 2 de acalabrutinib-venetoclax-obinutuzumab la MRD se emplea como desenlace y para decidir la duración del tratamiento [9][12].

## 8b. GES Chile: problema de salud N.º 45 «Leucemia en personas de 15 años y más»

!!! warning "Información parcial"
    Lo siguiente proviene del decreto GES vigente desde el 1 de diciembre de 2025 (D.S. N.º 29/2025) y de documentos de aseguradoras [21]. **No** se pudo acceder al protocolo técnico de auge.minsal.cl ni al detalle de las «seis nuevas terapias para leucemia» anunciadas por Minsal, por lo que **los criterios clínicos de acceso y los fármacos exactos cubiertos para LLC están pendientes [PV]**. Antes de derivar o prescribir, confirma en el sitio del Minsal/Fonasa o con tu aseguradora.

- **Vigencia:** D.S. N.º 29/2025 (publicado en el Diario Oficial el 28-nov-2025; 90 problemas de salud GES) [21].
- **Garantías (según documentos revisados):** acceso a confirmación diagnóstica, tratamiento y seguimiento con plazos máximos (60/10/30 días en las garantías de oportunidad citadas por las aseguradoras); copago del 20 % con tope anual de 122 UF [21] — **[PV]** confirmar cada plazo en el texto del decreto.
- **Guía clínica nacional:** GPC Minsal «Leucemia Crónica» 2018 [22] (anterior a la terapia dirigida de duración fija; no refleja el estándar actual de esta página).
- **Glosa ambigua:** un documento de canasta menciona «apto/r venetoclax» sin definir la condición; no la interpretes sin el protocolo oficial **[PV]**.
- **Valores de canasta 2025/2026** (Resolución Exenta 403, Diario Oficial 25-mar-2026): no transcritos aún **[PV]**.

## 8c. Epidemiología en Chile

En 2024 se diagnosticaron **1.028 leucemias** en personas ≥15 años, de las cuales 458 (45 %) correspondieron a leucemia crónica; el **50 % (~229 casos)** correspondería a LLC. Edad media de presentación: **65 años**; incidencia ajustada: **1,1 por 100.000 hab./año** [36]. **[V-TF]**

## 9. Recaída

ESMO 2024 actualizó el tratamiento de primera línea **y de la recaída** con nuevas terapias dirigidas [8] **[V-RS]**. El algoritmo de recaída se desarrollará tras revisar el texto completo **[PV]**.

## 10. Puntos clave para residentes e internos

1. **No toda LLC se trata**: se trata la enfermedad activa según iwCLL.
2. **Antes de tratar**: FISH/TP53 e IGHV; condicionan la elección.
3. La primera línea es hoy **terapia dirigida**, continua (BTKi) o **de duración fija** con venetoclax.
4. AMPLIFY **no incluyó** del(17p)/TP53.
5. Con venetoclax: **riesgo de lisis tumoral** y **escalada gradual**.
6. Con BTKi: **fibrilación auricular, sangrado** e interacciones.
7. Vigilar **infecciones** (incluidas virales y COVID-19) y la **neutropenia**.

## 11. Referencias de esta página

Numeración de la [lista completa](../referencias.md): **[6]** iwCLL 2018 · **[7]** ESMO 2020 · **[8]** ESMO actualización 2024 · **[9]** AMPLIFY · **[10]** CLL14 a 6 años · **[11]** CLL14 a 5 años · **[12]** Fase 2 acalabrutinib-venetoclax-obinutuzumab · **[13]** CLL-IPI · **[14]** Zanubrutinib (revisión) · **[15]** FLAIR (calidad de vida) · **[16]** Respuesta y MRD · **[17]** Ficha técnica venetoclax · **[21]** D.S. 29/2025 GES · **[22]** GPC Minsal Leucemia Crónica 2018.

## 12. Pendientes para completar la página

- [ ] Texto completo de iwCLL 2018 [6]: diagnóstico, indicaciones, respuesta, soporte.
- [ ] Texto completo de ESMO 2020/2024 [7][8]: algoritmos por escenario, recaída.
- [ ] Publicaciones primarias de CLL13, FLAIR (ibrutinib-venetoclax), SEQUOIA, ALPINE, ELEVATE-TN.
- [x] Dosis y escalada de venetoclax desde ficha técnica UE [17] (falta ficha ISP Chile).
- [ ] GES: protocolo Minsal N.º 45, fármacos cubiertos para LLC, tabla de canastas.
- [ ] Variables y cortes del CLL-IPI [13].
- [ ] Transformación de Richter y citopenias autoinmunes asociadas (enlace a [PTI](../benigna/pti-adulto.md)).
