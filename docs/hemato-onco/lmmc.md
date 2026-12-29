# Leucemia mielomonocítica crónica (LMMC)

!!! info "Ficha de la página"
    **Última revisión:** 2026-12-28 · **Fuente base:** OMS 2022 [59], CPSS-Mol (Elena et al. 2016) [69], Patnaik & Tefferi 2024 [70], recomendaciones EBMT 2024 [217] · **Alcance:** adultos ≥ 18 años.

---

## Apunte visual

![Apunte visual: diagnóstico de la LMMC](../img/apuntes/lmmc-1-diagnostico.png){ width="660" }

[Descargar en PNG](../img/apuntes/lmmc-1-diagnostico.png){ download }

![Apunte visual: riesgo en la LMMC](../img/apuntes/lmmc-2-riesgo.png){ width="660" }

[Descargar en PNG](../img/apuntes/lmmc-2-riesgo.png){ download }

![Apunte visual: tratamiento de la LMMC](../img/apuntes/lmmc-3-tratamiento.png){ width="660" }

[Descargar en PNG](../img/apuntes/lmmc-3-tratamiento.png){ download }

## 1. Resumen rápido

1. La LMMC es una **neoplasia mieloide clonal** con rasgos superpuestos de mielodisplasia y mieloproliferación. La OMS 2022 la reclasificó en la categoría **"MDS/MPN"** (mielodisplásico/mieloproliferativo) [V-RS] [59].
2. El requisito clave es la **monocitosis persistente ≥ 0,5 × 10⁹/L y ≥ 10 %** en sangre periférica, más criterios de apoyo que dependen de la cifra de monocitos [V-TF] [59].
3. Las mutaciones más frecuentes son *TET2* (~60 %), *SRSF2* (~50 %), *ASXL1* (~40 %) y *RAS* (KRAS/NRAS ~30 %); > 95 % de pacientes portan ≥ 1 mutación somática [V-RS] [70].
4. El **CPSS-Mol** (Molecular CMML-Specific Prognostic Score) integra citogenética, mutaciones (*ASXL1*, *NRAS*, *RUNX1*, *SETBP1*), dependencia transfusional, leucocitos y blastos en 4 grupos de riesgo [V-TF] [219].
5. El **alo-TPH** es la única terapia curativa; se considera en los candidatos de mayor riesgo (intermedio-2/alto) con donante adecuado [70][217]. La transformación a LMA ocurre en ~15-20 % a 3-5 años [V-RS] [70].

---

## 2. Definición y epidemiología

La **leucemia mielomonocítica crónica (LMMC)** es una neoplasia mieloide clonal clasificada dentro del grupo **MDS/MPN** (síndromes con superposición mielodisplásica/mieloproliferativa). Combina:

- **Monocitosis clonal persistente** en sangre periférica.
- **Displasia** frecuente en ≥ 1 línea mieloide (no es obligatoria si la monocitosis es ≥ 1 × 10⁹/L y hay otro criterio de apoyo).
- **Rasgos mieloproliferativos** variables (leucocitosis, esplenomegalia).

### Epidemiología

| Parámetro | Dato |
|---|---|
| Incidencia | ~0,4-1/100 000 habitantes/año |
| Mediana de edad al diagnóstico | 72-76 años |
| Relación hombre : mujer | ~2-3 : 1 |
| Transformación a LMA | ~15-20 % a 3-5 años |
| Mediana de supervivencia global | ~20-40 meses (variable por riesgo) |

---

## 3. Fisiopatología

```mermaid
flowchart TD
    A["HSC con mutación<br>fundadora<br>(TET2, ASXL1)"] --> B["Expansión clonal<br>monocítica"]
    B --> C{"Fenotipo<br>predominante"}
    C --> D["MD-LMMC<br>(mielodisplásico)<br>WBC < 13 × 10⁹/L"]
    C --> E["MP-LMMC<br>(mieloproliferativo)<br>WBC ≥ 13 × 10⁹/L"]
    D --> F["Citopenias<br>predominantes"]
    E --> G["Leucocitosis<br>esplenomegalia<br>síntomas constitucionales"]
    F --> H{"Evolución clonal<br>(mutaciones RAS,<br>↑ blastos)"}
    G --> H
    H --> I["Transformación<br>a LMA"]
    
    style A fill:#e8f5e9,stroke:#388e3c
    style D fill:#e3f2fd,stroke:#1565c0
    style E fill:#fff3e0,stroke:#ef6c00
    style I fill:#b71c1c,stroke:#b71c1c,color:#fff
```

### Paisaje mutacional

| Gen | Frecuencia | Vía | Significado |
|---|---|---|---|
| *TET2* | ~60 % | Metilación del ADN | Fundadora frecuente; *TET2* mutado con *ASXL1* normal es un genotipo favorable [70] |
| *SRSF2* | ~50 % | Splicing de ARN | Casi específica de LMMC (p.P95H/L/R) |
| *ASXL1* | ~40 % | Remodelación de cromatina | **Pronóstico adverso**; incluida en CPSS-Mol |
| *KRAS/NRAS* | ~30 % | Señalización RAS/MAPK | Fenotipo proliferativo; incluida en CPSS-Mol |
| *RUNX1* | ~15 % | Factor de transcripción | Pronóstico adverso; incluida en CPSS-Mol |
| *SETBP1* | ~10-15 % | Regulación de SET | Pronóstico adverso; incluida en CPSS-Mol |
| *CBL* | ~10-15 % | Ubiquitina ligasa | Mutación activadora RAS-like |
| *JAK2* V617F | ~5-10 % | Señalización JAK-STAT | Fenotipo mieloproliferativo |
| *DNMT3A* | ~5-10 % | Metilación del ADN | **Pronóstico adverso** [70] |

!!! note "Diagnóstico molecular"
    > 95 % de los pacientes con LMMC portan al menos 1 mutación somática detectable por NGS. La mutación de *SRSF2* es altamente sugestiva de LMMC en el contexto de monocitosis [V-RS] [70].

---

## 4. Presentación clínica

### Formas clínicas

| Subtipo | Definición | Características |
|---|---|---|
| **MD-LMMC** (mielodisplásico) | WBC < 13 × 10⁹/L | Citopenias predominantes, menor esplenomegalia |
| **MP-LMMC** (mieloproliferativo) | WBC ≥ 13 × 10⁹/L | Leucocitosis, esplenomegalia, síntomas constitucionales |

### Síntomas

| Manifestación | Frecuencia |
|---|---|
| Astenia y síntomas de anemia | 60-80 % |
| Esplenomegalia | 30-50 % (más frecuente en MP-LMMC) |
| Hepatomegalia | 15-25 % |
| Infecciones recurrentes | 20-30 % |
| Sangrado/equimosis | 15-25 % |
| Síntomas constitucionales (sudoración, pérdida de peso) | 20-40 % |
| Manifestaciones autoinmunes | 10-20 % (vasculitis, artritis, serositis) |
| Infiltración cutánea | 5-10 % |

!!! tip "Sospecha clínica"
    Pensar en LMMC ante **monocitosis persistente > 0,5 × 10⁹/L** (> 3 meses) en paciente > 60 años, especialmente si se acompaña de citopenias, esplenomegalia o manifestaciones autoinmunes.

---

## 5. Diagnóstico

### 5.1 Criterios diagnósticos OMS 2022 [59]

**Requisitos (todos obligatorios)** [V-TF]:

1. Monocitosis **absoluta ≥ 0,5 × 10⁹/L y relativa ≥ 10 %**, persistente.
2. Blastos (incluidos monoblastos y promonocitos) **< 20 %** en SP y MO.
3. No cumple criterios de LMC ni de otra neoplasia mieloproliferativa.
4. No cumple criterios de neoplasias mieloides/linfoides con fusiones de tirosina quinasa (p. ej., *PDGFRA*, *PDGFRB*).

**Criterios de apoyo:**

| N.º | Criterio de apoyo |
|---|---|
| 1 | Displasia en ≥ 1 línea mieloide (≥ 10 % de las células de esa línea) |
| 2 | Anomalía citogenética o molecular clonal adquirida |
| 3 | Partición anormal de monocitos (clásicos MO1 > 94 %, sin enfermedad autoinmune o inflamatoria activa) |

| Monocitos | Se exige |
|---|---|
| **≥ 1 × 10⁹/L** | Al menos **1** criterio de apoyo |
| **0,5 a < 1 × 10⁹/L** | Criterios de apoyo **1 y 2** |

!!! warning "Cambio OMS 2022"
    El umbral de monocitos se redujo de ≥ 1,0 a **≥ 0,5 × 10⁹/L**, incorporando la antes llamada LMMC oligomonocítica. Como guía práctica, se exige una monocitosis sostenida **> 3 meses** [70].

### 5.2 Subclasificación por blastos (OMS 2022) [59]

| Subtipo | Blastos en SP | Blastos en MO |
|---|---|---|
| **LMMC-1** | < 5 % | < 10 % |
| **LMMC-2** | 5-19 % | 10-19 % |

!!! note "Ya no existe la LMMC-0"
    La OMS 2022 eliminó la categoría LMMC-0 [V-TF] [59].

### 5.3 Estudio diagnóstico

| Examen | Objetivo |
|---|---|
| Hemograma con frotis manual y recuento diferencial | Confirmar monocitosis y proporción; buscar displasia |
| **Citometría de flujo** de monocitos (partición) | Monocitos clásicos (CD14⁺/CD16⁻) > 94 % apoyan el diagnóstico |
| Aspirado y biopsia de MO | Displasia, blastos, celularidad, fibrosis |
| **Cariotipo convencional** | Anomalías en ~30 % (+8, -7/del7q, anomalías 12p, i(17q)) |
| **NGS** (panel mieloide) | Mutaciones somáticas (confirma clonalidad; > 95 % tienen ≥ 1 mutación); necesario para CPSS-Mol |
| BCR::ABL1 (FISH o PCR) | **Excluir LMC** (obligatorio) |
| PDGFRA/PDGFRB reordenamientos | Excluir neoplasias mieloides con eosinofilia y reordenamientos |
| Ecografía abdominal | Esplenomegalia, hepatomegalia |
| Perfil bioquímico, LDH | Actividad de enfermedad |

### 5.4 Diagnóstico diferencial de monocitosis

| Causa | Clave para distinguir |
|---|---|
| Monocitosis reactiva (infecciones crónicas, autoinmunidad, neoplasias) | Transitoria, < 3 meses, sin clonalidad |
| CHIP/CCUS con monocitosis | No cumple los requisitos y criterios de apoyo de la OMS |
| LMC | BCR::ABL1 positiva |
| Leucemia mieloide aguda (monocítica) | ≥ 20 % blastos |
| Neoplasia mieloide con eosinofilia | Reordenamientos PDGFRA/B |

---

## 6. Estratificación de riesgo

### 6.1 CPSS-Mol (Elena et al., *Blood* 2016) [69][219]

**Paso 1 · Puntaje genético**

| Variable | Puntos |
|---|---|
| Citogenética: normal o −Y aislado | 0 |
| Citogenética: otras alteraciones | 1 |
| Citogenética: +8, cariotipo complejo (≥ 3) o alteraciones del cromosoma 7 | 2 |
| *ASXL1* mutado | 1 |
| *NRAS* mutado | 1 |
| *SETBP1* mutado | 1 |
| *RUNX1* mutado | **2** |

Grupo genético según la suma: **bajo** 0 · **intermedio-1** 1 · **intermedio-2** 2 · **alto** ≥ 3.

**Paso 2 · CPSS-Mol**

| Variable | Puntos |
|---|---|
| Grupo genético: bajo / int-1 / int-2 / alto | 0 / 1 / 2 / 3 |
| Blastos en MO ≥ 5 % | 1 |
| Leucocitos ≥ 13 × 10⁹/L | 1 |
| Dependencia transfusional de glóbulos rojos | 1 |

| Riesgo CPSS-Mol | Puntos | Mediana de SG | Incidencia de LMA a 48 meses |
|---|---|---|---|
| **Bajo** | 0 | No alcanzada (> 144 meses) | 0 % |
| **Intermedio-1** | 1 | 64 meses | 3 % |
| **Intermedio-2** | 2-3 | 37 meses | 21 % |
| **Alto** | ≥ 4 | 18 meses | 48 % |

Puntajes y resultados según la guía del Nordic MDS Group [V-TF] [219], basada en la publicación original [V-RS] [69].

### 6.2 Mayo Molecular Model [70]

Un punto por cada factor: *ASXL1* truncante, monocitos > 10 × 10⁹/L, Hb < 10 g/dL, plaquetas < 100 × 10⁹/L y células mieloides inmaduras circulantes [V-RS].

| Riesgo | Factores | Mediana de SG |
|---|---|---|
| Bajo | 0 | 97 meses |
| Intermedio-1 | 1 | 59 meses |
| Intermedio-2 | 2 | 31 meses |
| Alto | ≥ 3 | 16 meses |

### 6.3 iCPSS (JCO 2026) [71]

El **iCPSS** combina mutaciones en 9 genes, parámetros hematológicos y citogenética en **5 grupos de riesgo**. Se desarrolló en 3013 pacientes y se validó en 516; además define 9 entidades moleculares. Reclasificó al 55 % de los pacientes y cambió el momento indicado del trasplante en el 31 % [V-RS] [71].

!!! note "En la práctica actual"
    El **CPSS-Mol** sigue siendo la referencia más difundida. Una validación externa en 511 pacientes mostró que el IPSS-M aplicado a LMMC rinde de forma comparable al iCPSS [V-RS] [220].

---

## 7. ¿Cuándo tratar?

### Indicaciones de tratamiento

| Indicación | Contexto |
|---|---|
| **Síntomas constitucionales** | Sudoración nocturna, pérdida de peso, fatiga limitante |
| **Esplenomegalia sintomática** | Dolor, saciedad precoz, citopenias por secuestro |
| **Citopenias progresivas** | Dependencia transfusional, neutropenia con infecciones |
| **Leucocitosis significativa** | WBC en ascenso, organomegalia progresiva |
| **Exceso de blastos** | En especial LMMC-2 (riesgo de transformación) |
| **Riesgo intermedio-2 o alto** | Evaluación de alo-TPH |

!!! info "Observación activa"
    Los pacientes de bajo riesgo, sin exceso de blastos, asintomáticos, sin citopenias significativas, pueden ser observados con hemograma cada 2-3 meses.

---

## 8. Algoritmo de tratamiento

```mermaid
flowchart TD
    A["Diagnóstico de LMMC"] --> B{"Clasificación<br>clínica"}
    
    B --> C["MD-LMMC<br>(WBC < 13)"]
    B --> D["MP-LMMC<br>(WBC ≥ 13)"]
    
    C --> E{"¿Citopenias<br>sintomáticas?"}
    E -- No --> F["Observación<br>hemograma c/2-3 meses"]
    E -- Sí --> G{"¿Exceso de blastos<br>o riesgo alto?"}
    
    D --> H["Citorreducción<br>Hidroxiurea<br>15-20 mg/kg/d VO"]
    
    G -- No --> I["AEE si anemia<br>(EPO < 500 UI/L)"]
    G -- Sí --> J["Agente hipometilante<br>Azacitidina 75 mg/m²<br>× 7d c/28d ó<br>Decitabina 20 mg/m²<br>× 5d c/28d"]
    
    H --> K{"¿Control con HU?"}
    K -- Sí --> L["Continuar HU<br>ajustar dosis"]
    K -- No --> J
    
    J --> M{"¿Candidato<br>a alo-TPH?"}
    M -- Sí --> N["Alo-TPH<br>(idealmente de entrada,<br>sin tratamiento previo)"]
    M -- No --> O["Continuar HMA<br>hasta progresión"]
    
    O --> P["Progresión/<br>transformación LMA"]
    P --> Q["Ensayo clínico<br>o soporte"]
    
    style A fill:#e3f2fd,stroke:#1565c0
    style H fill:#fff3e0,stroke:#ef6c00
    style J fill:#e8eaf6,stroke:#283593
    style N fill:#e8f5e9,stroke:#2e7d32
    style Q fill:#ffcdd2,stroke:#c62828
```

---

## 9. Fármacos y dosis

| Fármaco | Dosis | Indicación | Notas | Verificación |
|---|---|---|---|---|
| **Hidroxiurea** | 15-20 mg/kg/d VO (ajustar por hemograma) | Citorreducción en MP-LMMC | Primera línea para control de leucocitosis/esplenomegalia; no altera historia natural | [V-RS] [70] |
| **Azacitidina** | 75 mg/m² SC × 7 días c/28 días | LMMC con exceso de blastos, citopenias o riesgo alto | Serie retrospectiva: respuesta global 43 %, RC 17 %, mediana de SG 29 meses [72] | [V-RS] [72] |
| **Decitabina** | 20 mg/m² IV × 5 días c/28 días | Alternativa a azacitidina | En LMMC proliferativa avanzada no mejoró la sobrevida libre de eventos ni la SG frente a hidroxiurea [216] | [V-RS] [216] |
| **Decitabina/cedazuridina** | 35/100 mg VO × 5 días c/28 días | Alternativa oral | Exposición similar a decitabina IV; verificar ficha técnica | [PV] |
| **Epoetina alfa** | 40 000-60 000 UI SC/semana | Anemia sintomática en MD-LMMC, EPO < 500 | Respuesta eritroide ~30-40 % | [V-RS] |
| **Ruxolitinib** | 10-20 mg VO c/12 h | Esplenomegalia refractaria, síntomas constitucionales (uso off-label) | Datos limitados en LMMC; puede mejorar esplenomegalia y síntomas | [PV] |

---

## 10. Evidencia clave

### DACOTA: decitabina vs. hidroxiurea [216]

Ensayo fase 3, 170 pacientes con LMMC proliferativa avanzada sin tratamiento previo; decitabina 20 mg/m² días 1-5 vs. hidroxiurea 1-4 g/d, ciclos de 28 días [V-RS].

| Desenlace | Decitabina | Hidroxiurea |
|---|---|---|
| Sobrevida libre de eventos (mediana), desenlace primario | 12,1 meses | 10,3 meses (HR 0,83; p = 0,27) |
| Respuesta | 63 % | 35 % |
| Sobrevida global (mediana) | 18,4 meses | 21,9 meses (p = 0,67) |

Decitabina redujo la progresión o transformación (HR causa-específica 0,62), a costa de más muertes sin progresión (HR 1,55).

### Otros estudios

| Estudio | Población | Aporte | Certeza |
|---|---|---|---|
| **CPSS-Mol** [69] | 214 pacientes + validación | Integra genética y clínica; SG desde > 144 a 18 meses | Media (retrospectivo) |
| **Azacitidina GFM** [72] | 76 pacientes | Respuesta 43 %, RC 17 %, SG mediana 29 meses | Baja (retrospectivo) |
| **iCPSS** [71] | 3013 + 516 pacientes | 5 grupos de riesgo, 9 entidades moleculares | Media |
| **EBMT** [217] | Panel de expertos | Algoritmos de selección y momento del alo-TPH | Consenso |

!!! warning "Evidencia limitada"
    El tratamiento farmacológico **no ha demostrado modificar el curso de la enfermedad**; el único ensayo fase 3 citado (DACOTA) no mostró beneficio de decitabina sobre hidroxiurea en sobrevida [216][70].

---

## 11. Seguridad y soporte

### Complicaciones y manejo

| Complicación | Manejo |
|---|---|
| **Anemia dependiente de transfusiones** | Soporte transfusional + quelación si ferritina > 1 000 ng/mL y expectativa de vida > 1 año |
| **Esplenomegalia masiva** | Hidroxiurea; radioterapia esplénica paliativa; esplenectomía excepcionalmente |
| **Infecciones recurrentes** | Profilaxis antibiótica en neutropenia grave; vacunación actualizada |
| **Manifestaciones autoinmunes** | Corticoides; azacitidina si componente hematológico |
| **Transformación a LMA** | Manejo como LMA secundaria (pronóstico pobre); considerar HMA → alo-TPH si elegible |

### Monitorización con hidroxiurea

| Parámetro | Frecuencia |
|---|---|
| Hemograma | Semanal al inicio → c/2-4 semanas cuando estable |
| Función renal | c/3 meses |
| Macrocitosis esperada | No es motivo de ajuste en sí misma |

---

## 12. Seguimiento y criterios de respuesta

### Criterios de respuesta MDS/MPN (consorcio internacional, 2015) [218]

| Respuesta | Definición resumida |
|---|---|
| **RC** | MO: blastos ≤ 5 %, maduración normal, celularidad normal para la edad, fibrosis ausente o ≤ grado 1. SP: leucocitos ≤ 10 × 10⁹/L, Hb ≥ 11 g/dL, plaquetas 100-450, neutrófilos ≥ 1, monocitos ≤ 1 × 10⁹/L, 0 % blastos, precursores neutrófilos ≤ 2 %. Sin enfermedad extramedular; mejoría periférica ≥ 8 semanas |
| **Remisión citogenética completa** | Desaparición de la alteración previa (cariotipo ≥ 20 metafases o FISH) |
| **Respuesta parcial** | Normalización del hemograma y de la hepatoesplenomegalia, con blastos medulares reducidos ≥ 50 % pero aún > 5 % |
| **Respuesta medular** | Óptima: criterios medulares de RC sin normalización periférica. Parcial: reducción ≥ 50 % de blastos (aún > 5 %) o menor fibrosis |
| **Beneficio clínico** | Mejoría eritroide, plaquetaria, neutrofílica, del bazo (≥ 50 %) o de síntomas (≥ 50 %) sin progresión |

[V-TF] [218]

### Calendario de seguimiento

| Período | Evaluación |
|---|---|
| Cada 1-3 meses (en tratamiento) | Hemograma con frotis (recuento diferencial con monocitos), bioquímica |
| Cada 3-6 meses (observación) | Hemograma, examen físico (bazo) |
| Cada 6-12 meses o según evolución | MO (aspirado ± biopsia) si cambios clínicos o progresión |
| Ante sospecha de transformación | MO urgente con citogenética y NGS |

---

## 13. Situaciones especiales

### 13.1 LMMC oligomonocítica

- Monocitos **0,5-0,99 × 10⁹/L** con ≥ 10 % del diferencial.
- Desde la OMS 2022 se diagnostica como LMMC, pero exige **displasia y clonalidad** (criterios de apoyo 1 y 2) [59].
- Manejo según estratificación de riesgo, con menos datos disponibles.

### 13.2 LMMC con eosinofilia

- Eosinófilos ≥ 1,5 × 10⁹/L en SP.
- **Excluir** reordenamientos PDGFRA/PDGFRB (suelen responder a imatinib).
- Si no hay reordenamiento: manejo como LMMC estándar.

### 13.3 Decisión de alo-TPH [217]

| Factor | Consideración |
|---|---|
| Candidatura | Integrar riesgo (CPSS-Mol, MMM), edad, comorbilidades (HCT-CI) y donante |
| Momento | Identificado el candidato, preferir **trasplante de entrada, sin tratamiento modificador previo**, cuando sea posible y sin importar el porcentaje de blastos [V-RS] [217] |
| Terapia puente | Si no es posible trasplantar de entrada, individualizar |
| Riesgo de transformación y recaída | Vigilar tras el trasplante según protocolo del centro |

---

## 14. Puntos clave para residentes e internos

!!! abstract "Para llevar"
    1. **Monocitosis persistente ≥ 0,5 × 10⁹/L y ≥ 10 %** (> 3 meses): pensar en LMMC; siempre excluir BCR::ABL1.
    2. **OMS 2022 redujo el umbral** de monocitos de 1,0 a 0,5 × 10⁹/L → diagnosticar más precozmente.
    3. **Solicitar NGS siempre**: > 95 % tienen mutaciones; *SRSF2* es casi patognomónica.
    4. **CPSS-Mol** es el score molecular de referencia; integra 4 genes (*ASXL1*, *NRAS*, *RUNX1*, *SETBP1*) + variables clínicas.
    5. **MD-LMMC vs. MP-LMMC** (corte en WBC 13 × 10⁹/L): la forma proliferativa se trata con **hidroxiurea** como primera línea citorreductora.
    6. **Azacitidina/decitabina** para exceso de blastos o citopenias significativas; en DACOTA la decitabina **no mejoró la sobrevida** frente a hidroxiurea.
    7. **Alo-TPH**: única opción curativa; considerarlo en alto riesgo y, si es candidato, idealmente de entrada.
    8. **GES Chile**: confirmar en el decreto si la LMMC está incluida en el problema 45 (leucemia en ≥ 15 años) [PV] [21].
    9. Vigilar transformación a LMA (~15-20 % a 3-5 años).

---

## 15. Autoevaluación

??? question "1. ¿Qué exige la OMS 2022 si los monocitos están entre 0,5 y 0,99 × 10⁹/L?"
    Además de los requisitos (monocitos ≥ 10 %, blastos < 20 % y exclusiones), deben cumplirse **displasia y anomalía clonal** (criterios de apoyo 1 y 2). Con ≥ 1 × 10⁹/L basta un criterio de apoyo [59].

??? question "2. ¿Qué mutación es casi patognomónica de LMMC?"
    La mutación de **SRSF2** (especialmente p.P95H/L/R), presente en ~50 % de los casos. Aunque no es exclusiva, su presencia en contexto de monocitosis apoya fuertemente el diagnóstico [70].

??? question "3. ¿Qué genes incluye el CPSS-Mol y cuál pesa más?"
    *ASXL1*, *NRAS*, *SETBP1* (1 punto) y **RUNX1 (2 puntos)**, sumados a la citogenética en un puntaje genético. A este se agregan blastos en MO, leucocitos y dependencia transfusional [219].

??? question "4. Un paciente con LMMC y WBC 25 × 10⁹/L con esplenomegalia: ¿cuál es la primera línea?"
    **Hidroxiurea** 15-20 mg/kg/d VO para citorreducción (MP-LMMC con WBC ≥ 13 × 10⁹/L). Evaluar CPSS-Mol para definir si necesita HMA y/o referencia a alo-TPH [70].

??? question "5. ¿Por qué es obligatorio solicitar BCR::ABL1 ante monocitosis?"
    Para **excluir LMC**, que puede presentarse con monocitosis. La presencia de BCR::ABL1 clasifica como LMC (con manejo completamente distinto: inhibidores de tirosina quinasa). Es un criterio de exclusión obligatorio para LMMC [59].

---

## 16. Referencias de esta página

→ Ver numeración completa en [Referencias verificadas](../referencias.md).

| Ref. | Cita abreviada | Verificación |
|---|---|---|
| [59] | Khoury JD, et al. WHO 5th edition: myeloid and histiocytic/dendritic neoplasms. *Leukemia* 2022. | [V-TF] |
| [69] | Elena C, et al. Clinical features and genetic lesions in CMML risk. *Blood* 2016. | [V-RS] |
| [70] | Patnaik MM, Tefferi A. CMML: 2024 update. *Am J Hematol* 2024. | [V-RS] |
| [71] | Lanino L, et al. Molecular-based ecosystem in CMML (iCPSS). *J Clin Oncol* 2026. | [V-RS] |
| [72] | Adès L, et al. Azacitidine in CMML (GFM). *Leuk Res* 2013. | [V-RS] |
| [216] | Itzykson R, et al. DACOTA. *J Clin Oncol* 2023. | [V-RS] |
| [217] | Onida F, et al. EBMT: allo-HCT in CMML. *Blood* 2024. | [V-RS] |
| [218] | Savona MR, et al. MDS/MPN response criteria. *Blood* 2015. | [V-TF] |
| [219] | Nordic MDS Group. Guía de LMMC. | [V-TF] |
| [220] | Palomo L, et al. IPSS-M en LMMC. *Blood Adv* 2026. | [V-RS] |
| [21] | Minsal Chile. GES problema N.º 45. | Lectura parcial |

---

## 17. Pendientes

- [ ] Confirmar en el decreto GES si la LMMC está incluida en el problema 45.
- [ ] Verificar frecuencias de síntomas y epidemiología contra una fuente primaria.
- [ ] Incorporar resultados de validación prospectiva del iCPSS.
- [ ] Confirmar disponibilidad de decitabina/cedazuridina oral en Chile.
- [ ] Agregar datos de ruxolitinib en LMMC cuando se publiquen ensayos controlados.
