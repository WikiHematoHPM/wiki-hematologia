# Linfoma primario del sistema nervioso central (y linfoma vitreorretiniano primario)

!!! info "Ficha de la página"
    **Última revisión:** 2026-12-26 · **Fuente:** guía de la British Society for Haematology (BSH) 2026 [213], leída a texto completo (**[V-TF]**). Refleja la práctica del Reino Unido: confirmar disponibilidad y protocolos locales. Los grados (p. ej., 1A) son GRADE, tal como los asigna la guía.

## Apunte visual

![Apunte visual: LPSNC, diagnóstico](../img/apuntes/lpsnc-1-diagnostico.png){ width="660" }

[Descargar en PNG](../img/apuntes/lpsnc-1-diagnostico.png){ download }

![Apunte visual: LPSNC, tratamiento](../img/apuntes/lpsnc-2-tratamiento.png){ width="660" }

[Descargar en PNG](../img/apuntes/lpsnc-2-tratamiento.png){ download }

## 1. Definición y alcance

Linfoma B difuso de células grandes que nace en encéfalo, médula espinal o leptomeninges. El linfoma vitreorretiniano primario (LVRP) afecta vítreo, retina o nervio óptico sin infiltrar el parénquima. Quedan fuera el compromiso secundario del SNC y los linfomas de duramadre o coroides.

!!! danger "Antes de la biopsia"
    **Evitar o minimizar los corticoides** (1B): aumentan las biopsias no diagnósticas. Si ya se dieron y queda lesión con realce, suspender y biopsiar pronto. Si la lesión desaparece, suspender y repetir RM en 4–6 semanas (si el paciente está estable) para biopsiar al recrecer.

## 2. Diagnóstico y etapificación

| Estudio | Recomendación |
|---|---|
| RM cerebral con contraste (T1, T2 FLAIR, difusión), con neurorradiólogo | Imagen de elección (1A). La RM sola **no** basta para diagnosticar |
| Biopsia guiada por imagen, con citología o corte por congelación intraoperatorio | Patrón de oro (1B); evitar la resección innecesaria |
| Citología + citometría de flujo en LCR o vítreo | Pueden ser diagnósticas con clínica y RM compatibles (1B) |
| Punción lumbar | Si es factible (2B); el LCR alterado empeora el pronóstico |
| *MYD88* L265P en ADN libre del LCR | Apoyo si la biopsia falla o es de riesgo inaceptable (2C) |
| *MYD88* en plasma | No usar (1A) |
| FDG-PET/CT (o TC de cuello, tórax, abdomen y pelvis) | En todos, para descartar enfermedad sistémica (1A) |
| Ecografía testicular | Considerar en hombres (2B) |
| Biopsia de médula ósea | No de rutina (1B); considerar si hay paraproteína o citopenia sin explicación |
| RM de columna | Solo con síntomas o signos (1B) |
| Evaluación oftalmológica | En todos (1B): hay compromiso vitreorretiniano en ~20 % |
| VIH, hepatitis B y C | En todos (1A) |

## 3. Algoritmo de tratamiento

```mermaid
flowchart TD
    A["LPSNC confirmado: evaluar aptitud (edad, ECOG, función de órganos)"] --> M{"¿Tolera metotrexato en dosis altas?"}
    M -- "No" --> P["Temozolomida, radioterapia cerebral, dexametasona, soporte"]
    M -- "Sí, ≤70 años y apto" --> X["MATRix x4"]
    M -- "Sí, no apto para MATRix, apto para trasplante" --> R["R-MA"]
    M -- "Sí, no apto para trasplante" --> RMP["R-MP + procarbazina de mantención"]
    X --> Q{"¿RC, RP o enfermedad estable?"}
    R --> Q
    Q -- "Sí" --> T["Consolidación: tiotepa + trasplante autólogo"]
    Q -- "No" --> S["Segunda línea (p. ej., RICE); consolidar si responde"]
```

Si la aptitud es dudosa o el compromiso funcional se debe al linfoma: **un ciclo inicial de rituximab + MTX en dosis altas** y reevaluar antes del ciclo 2 (1C). Ofrecer ensayo clínico siempre que sea posible (1A).

## 4. Inducción

**Metotrexato (MTX) en dosis altas:** ≥3 g/m², con 500 mg/m² en 30 minutos y luego infusión de 2–4 h (1A). No suele requerir reducción si el aclaramiento de creatinina es ≥50 mL/min.

!!! note "Dato que no cuadra en la guía"
    El texto corrido dice bolo inicial de "500 mg" y la recomendación formal "500 mg/m²". Aquí se usa la recomendación formal; **confirmar en el protocolo local** antes de prescribir.

| Perfil | Esquema | Notas |
|---|---|---|
| ≤70 años y apto (ECOG 0–3 si <65; 0–2 si 65–70) | **MATRix** ×4 (MTX, citarabina, tiotepa, rituximab) (1A) | G-CSF y profilaxis de infecciones; cosechar progenitores tras el ciclo 1 o 2 |
| No apto para MATRix, posible trasplante (habitualmente ≤80 años) | **R-MA** (MTX, citarabina, rituximab) (1B) | Enfoque MARTA: 2 ciclos con 4 dosis de citarabina (2B); o 2–3 dosis por ciclo y 3–4 ciclos (2C) |
| No apto para trasplante, tolera MTX | **R-MP** (rituximab, MTX, procarbazina) (1B) | PRIMAIN (≥65 años): SG a 2 años 48 %; mortalidad por tratamiento 5 % |
| No tolera MTX | Quimioterapia oral (temozolomida), radioterapia, dexametasona o soporte (2C) | |

- En el primer ciclo de MATRix, si hay mal estado funcional o corticoides en dosis significativas: considerar citarabina −25 % (omitir la cuarta dosis) (1B).
- **No** se recomienda quimioterapia intratecal (1B).
- La guía no detalla las dosis de MATRix, R-MA ni R-MP: usar el protocolo del estudio **[PV]**.
- IELSG32 (MATRix): SLP a 7 años 52 % por intención de tratar; SG a 7 años 70 % en quienes completaron MATRix y trasplante.

## 5. Consolidación

- **Tiotepa + trasplante autólogo** en los elegibles (1A).
    - Tiotepa total 20 mg/kg; reducir a **10 mg/kg** en >70 años o con comorbilidades relevantes (1B).
    - Acondicionamiento habitual: carmustina + tiotepa.
    - **No usar BEAM** (1B).
- **Sin trasplante:** radioterapia cerebral total según edad y respuesta, o mantención con procarbazina (6 ciclos de 100 mg/día, 5 días cada 4 semanas en PRIMAIN). Pesar siempre el riesgo neurocognitivo (1B).

| Respuesta | ≥60 años | <60 años |
|---|---|---|
| RC | Sin consolidación, o dosis baja 23,4 Gy/13 fx | 23,4 Gy/13 fx o 30,6 Gy/17 fx |
| RP | 23,4 Gy/13 fx ± sobreimpresión 10–12 Gy | 30,6 Gy/17 fx ± sobreimpresión 6–10 Gy |

El campo debe incluir los dos tercios posteriores de las órbitas y llegar al borde inferior de C1 (1B).

## 6. Respuesta y seguimiento

- RM cada 2 ciclos y al final de la inducción; luego 1–2 meses tras el trasplante o 3 meses tras la radioterapia (1B). Evaluar todos los compartimentos afectados (LCR, ojo).
- Criterios IPCG 2005.
- Con realce residual: RM cada 3–4 meses por 2 años (1B). En RC: RM o seguimiento clínico (2C).

## 7. Recaída o refractariedad

No hay estándar. Reevaluar en comité, reetapificar y considerar nueva biopsia si la RM es atípica.

- Trasplante con tiotepa si no lo recibió antes y es apto (1B).
- Repetir MTX en dosis altas si respondió bien antes (2B); el texto lo reserva para recaídas >1 año.
- Esquemas con ifosfamida (RICE, TIER) en refractarios o recaída precoz (2B).
- Ibrutinib: SLP mediana 4–5 meses; lenalidomida + rituximab: 3,9 meses; pembrolizumab: 2,6 meses. Como monoterapia son paliativos.
- CAR-T: emergente; según la guía, axi-cel tiene indicación ampliada en EE. UU. y no está disponible en el Reino Unido para esto.

!!! note "Otro punto que no coincide"
    La figura 1 de la guía señala mala respuesta probable a la segunda línea en recaídas a menos de **3 años**, mientras el texto fija en **1 año** el límite para repetir MTX. Miden cosas distintas o la guía es inconsistente: decidir caso a caso.

## 8. Situaciones especiales

**Personas con VIH (LPSNC asociado a VEB):** 6 ciclos de rituximab + MTX en dosis altas con terapia antirretroviral (1C). No se indica intensificar ni consolidar (1C). Si el VIH está controlado y el tumor es VEB negativo, tratar como inmunocompetente.

**Linfoma vitreorretiniano primario**

- Si el paciente es apto: protocolo con MTX en dosis altas (1C).
- Consolidación posible: radioterapia ocular bilateral hasta 36 Gy, o trasplante en seleccionados (2B).
- No apto: radioterapia orbitaria bilateral o tratamiento intravítreo (MTX o rituximab) (2C).
- Recaída: como LPSNC recidivado; trasplante si es apto (1B).

## 9. Evaluación neurocognitiva

- Cribado basal y seriado con instrumento validado, de preferencia **MoCA** (1B), más ánimo y calidad de vida (2A).
- MoCA ≤21 impide una evaluación neuropsicológica formal significativa (2B).
- Derivar precozmente a equipo multidisciplinario (1B).

## 10. Puntos clave para residentes e internos

1. Lesión cerebral sospechosa: no dar corticoides antes de la biopsia, salvo necesidad.
2. La RM orienta; el diagnóstico es histológico o citológico.
3. Siempre PET/CT, ojo y serología viral.
4. El MTX en dosis altas es la base.
5. La aptitud se reevalúa en cada ciclo.
6. Consolidación preferida: tiotepa + trasplante autólogo.

## 11. Referencias de esta página

[213]: ver la [lista completa](../referencias.md).

## 12. Pendientes

- [ ] Dosis de MATRix, R-MA, R-MP y acondicionamiento desde los protocolos originales **[PV]**.
- [ ] Disponibilidad y cobertura en Chile **[PV]**.
