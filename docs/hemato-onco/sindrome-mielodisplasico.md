# Síndrome mielodisplásico (SMD)

!!! info "Ficha de la página"
    **Última revisión:** 2026-12-28 · **Fuente base:** OMS 2022 [59], ICC 2022 [60], IPSS-M (Bernard et al. 2022) [61], NCCN Guidelines MDS v4.2025 [PV] · **Alcance:** adultos ≥ 18 años. No cubre SMD pediátrico.

---

## Apunte visual

![Apunte visual: diagnóstico y riesgo del SMD](../img/apuntes/smd-1-diagnostico.png){ width="660" }

[Descargar en PNG](../img/apuntes/smd-1-diagnostico.png){ download }

![Apunte visual: SMD de bajo riesgo](../img/apuntes/smd-2-bajo-riesgo.png){ width="660" }

[Descargar en PNG](../img/apuntes/smd-2-bajo-riesgo.png){ download }

![Apunte visual: SMD de alto riesgo](../img/apuntes/smd-3-alto-riesgo.png){ width="660" }

[Descargar en PNG](../img/apuntes/smd-3-alto-riesgo.png){ download }

---

## 1. Resumen rápido

1. Los SMD son **neoplasias mieloides clonales** caracterizadas por displasia medular, citopenias y riesgo variable de transformación a LMA. La OMS 2022 los renombró **"neoplasias mielodisplásicas"** para reflejar su carácter neoplásico [V-RS] [59].
2. La clasificación OMS 2022 prioriza la **genética sobre la morfología**: define entidades por *del(5q)*, mutación de *SF3B1* y *TP53* bialélico, con puntos de corte de blastos adaptados [V-RS] [59][60].
3. El **IPSS-M** (Molecular International Prognostic Scoring System) integra 31 genes mutados + parámetros hematológicos y citogenéticos en 6 categorías de riesgo; restratifica al ~46 % de los pacientes respecto al IPSS-R [V-RS] [61].
4. El tratamiento se guía por riesgo: **SMD de bajo riesgo** → soporte, AEE, luspatercept (primera línea en anemia transfusión-dependiente, sobre todo RS+/*SF3B1*, COMMANDS [63]), imetelstat (post-AEE, IMerge [64]); **SMD de alto riesgo** → azacitidina ± alo-TPH [V-RS] [65].
5. El **alo-TPH** sigue siendo la **única terapia con potencial curativo**; la decisión de trasplante se apoya ahora en el IPSS-M y la puntuación DSS (Tentori, JCO 2024) [V-RS] [67].

---

## 2. Definición y epidemiología

Las **neoplasias mielodisplásicas (SMD)** son un grupo heterogéneo de neoplasias mieloides clonales de la célula madre hematopoyética, caracterizadas por:

- **Hematopoyesis ineficaz** con displasia en ≥ 1 línea mieloide.
- **Citopenias periféricas** (anemia, neutropenia, trombocitopenia).
- **Riesgo de transformación a LMA** (~30 % en el curso global).

### Epidemiología

| Parámetro | Dato |
|---|---|
| Incidencia global | ~4-5/100 000 habitantes/año [V-RS] |
| Mediana de edad al diagnóstico | 70-75 años |
| Relación hombre : mujer | ~1,5-1,8 : 1 |
| SMD relacionado con terapia | ~10-15 % de todos los SMD |
| Transformación a LMA | ~30 % acumulada |

!!! warning "Población chilena"
    En el listado de diagnósticos del GES **problema N.° 45 "Leucemia en personas de 15 años y más"** no se encontró "síndrome mielodisplásico" (revisión de un listado publicado por una isapre, no del decreto). **Confirmar la cobertura** en la norma vigente antes de informarla al paciente [PV].

---

## 3. Fisiopatología

```mermaid
flowchart TD
    A["Célula madre hematopoyética<br>(HSC) normal"] --> B["Mutación fundadora<br>(p. ej., TET2, DNMT3A, ASXL1)"]
    B --> C["Hematopoyesis clonal<br>(CHIP)"]
    C --> D{"Acumulación de<br>mutaciones cooperadoras"}
    D --> E["SMD establecido<br>Displasia + citopenias"]
    E --> F{"Evolución clonal"}
    F --> G["SMD de alto riesgo<br>(exceso de blastos)"]
    G --> H["Transformación<br>a LMA"]
    
    style A fill:#e8f5e9,stroke:#388e3c
    style C fill:#fff3e0,stroke:#f57c00
    style E fill:#fff9c4,stroke:#fbc02d
    style G fill:#ffcdd2,stroke:#d32f2f
    style H fill:#b71c1c,stroke:#b71c1c,color:#fff
```

### Mecanismos clave

| Vía | Genes frecuentes | Efecto |
|---|---|---|
| Metilación del ADN | *DNMT3A*, *TET2*, *IDH1/2* | Desregulación epigenética → diferenciación anómala |
| Splicing de ARN | *SF3B1*, *SRSF2*, *U2AF1*, *ZRSR2* | Splicing aberrante → proteínas disfuncionales |
| Remodelación de cromatina | *ASXL1*, *EZH2*, *BCOR* | Alteración de la estructura cromatínica |
| Factores de transcripción | *RUNX1*, *ETV6*, *GATA2* | Diferenciación mieloide bloqueada |
| Señalización | *NRAS*, *KRAS*, *CBL*, *JAK2* | Ventaja proliferativa |
| Respuesta al daño del ADN | *TP53* | Inestabilidad genómica, resistencia a apoptosis |
| Cohesinas | *STAG2*, *RAD21*, *SMC3* | Segregación cromosómica anómala |

La combinación de mutaciones cooperadoras, el microambiente medular alterado (inflamación estéril, disfunción inmune) y la presión selectiva explican la heterogeneidad clínica del SMD.

---

## 4. Presentación clínica

### Síntomas por citopenia

| Citopenia | Manifestación |
|---|---|
| **Anemia** (80-90 %) | Astenia, disnea de esfuerzo, palidez, taquicardia |
| **Neutropenia** (50 %) | Infecciones recurrentes (bacterianas, fúngicas) |
| **Trombocitopenia** (40-50 %) | Equimosis, petequias, sangrado mucoso |

### Hallazgos orientadores

- **Macrocitosis** (VCM elevado) sin déficit de B₁₂/folato.
- **Citopenia persistente inexplicada** ≥ 4 meses.
- Monocitosis o alteraciones morfológicas en el frotis (neutrófilos hiposegmentados tipo pseudo-Pelger-Huët, plaquetas gigantes, sideroblastos en anillo).
- 10-20 % de los pacientes se diagnostican como hallazgo incidental en hemograma de rutina.

!!! tip "Sospecha clínica"
    Todo paciente > 60 años con **citopenia inexplicada** (especialmente anemia macrocítica) debe evaluarse con **frotis de sangre periférica** y derivarse a hematología si la sospecha persiste tras excluir causas comunes.

---

## 5. Diagnóstico

### 5.1 Estudio inicial

| Examen | Objetivo |
|---|---|
| Hemograma con frotis manual | Citopenias, displasia, blastos circulantes |
| Reticulocitos | Respuesta medular (habitualmente inadecuada) |
| Perfil de hierro, B₁₂, folato | Excluir carencias |
| EPO sérica | Orienta selección terapéutica (< 500 UI/L favorece respuesta a AEE) |
| LDH, haptoglobina, bilirrubina | Evaluar hemólisis concomitante |
| Creatinina, función hepática | Comorbilidades |
| **Aspirado y biopsia de médula ósea** | Celularidad, displasia (≥ 10 % en ≥ 1 línea), blastos, sideroblastos en anillo |
| **Citogenética convencional** (cariotipo, ≥ 20 metafases) | Clasificación y pronóstico |
| **FISH** (panel SMD: -5/del5q, -7/del7q, +8, del20q) | Complementa cariotipo |
| **Panel de NGS** (≥ 31 genes para IPSS-M) | Clasificación genética (OMS 2022), pronóstico (IPSS-M), decisión terapéutica |
| Citometría de flujo | Detección de clon HPN, perfil inmunofenotípico aberrante |

### 5.2 Clasificación OMS 2022 [59]

La **5.ª edición de la clasificación OMS (2022)** renombra los SMD como **"neoplasias mielodisplásicas"** y prioriza la genética:

| Entidad OMS 2022 | Criterio definitorio clave |
|---|---|
| **SMD con blastos bajos y del(5q) aislada** (MDS-5q) | del(5q) sola o con 1 anomalía adicional (excepto −7/del7q); blastos MO < 5 % y SP < 2 % |
| **SMD con blastos bajos y mutación *SF3B1*** (MDS-SF3B1) | Blastos MO < 5 % y SP < 2 %; sin del(5q), −7 ni cariotipo complejo; *SF3B1* (VAF ≥ 5 %). ≥ 15 % de sideroblastos en anillo puede reemplazar a la mutación |
| **SMD con inactivación bialélica de *TP53*** (MDS-biTP53) | ≥ 2 mutaciones de *TP53*, o 1 con pérdida de la otra copia; blastos < 20 % |
| SMD con blastos bajos (MDS-LB) | Blastos MO < 5 % y SP < 2 %, sin las alteraciones anteriores |
| SMD hipoplásico (MDS-h) | Celularidad ≤ 25 % ajustada por edad |
| SMD con blastos aumentados 1 (MDS-IB1) | Blastos MO 5-9 % o SP 2-4 % |
| SMD con blastos aumentados 2 (MDS-IB2) | Blastos MO 10-19 % o SP 5-19 %, o bastones de Auer |
| SMD con fibrosis (MDS-f) | Fibrosis medular significativa con blastos MO 5-19 % o SP 2-19 % |

### 5.3 Clasificación ICC 2022 [60]

La clasificación **ICC (International Consensus Classification) 2022** corre en paralelo con puntos comunes y diferencias:

| Aspecto | OMS 2022 | ICC 2022 |
|---|---|---|
| Nomenclatura | "Neoplasias mielodisplásicas" | Mantiene "síndromes mielodisplásicos" |
| Blastos 10-19 % | SMD con blastos aumentados 2 (MDS-IB2) | Categoría **SMD/LMA**; con alteraciones genéticas definitorias de LMA, el umbral de LMA es 10 % |
| Entidad TP53 | MDS-biTP53 | "Neoplasias mieloides con *TP53* mutado" (incluye SMD y LMA) |
| *SF3B1* | VAF ≥ 5 %; ≥ 15 % de sideroblastos en anillo puede reemplazar a la mutación | VAF ≥ 10 %, sin mutación de *RUNX1*; los sideroblastos no reemplazan a la mutación |

!!! note "En la práctica"
    Ambas clasificaciones se usan simultáneamente. Lo esencial para el clínico: **siempre solicitar NGS** (al menos los 31 genes del IPSS-M + *TP53*) y **cariotipo convencional** al diagnóstico.

---

## 6. Estratificación de riesgo

### 6.1 IPSS-R (revisado, 2012)

El **IPSS-R** (Greenberg et al., Blood 2012) utiliza:

- **Citogenética** (5 grupos de riesgo).
- **Porcentaje de blastos en MO** (0-2 %, 2-5 %, 5-10 %, > 10 %).
- **Hemoglobina**, **plaquetas**, **neutrófilos**.

→ 5 categorías: Very Low / Low / Intermediate / High / Very High.

### 6.2 IPSS-M (Molecular, 2022) [61]

El **IPSS-M** (Bernard et al., *NEJM Evidence* 2022) incorpora **31 genes** mutacionales a los parámetros del IPSS-R:

| Componente | Detalle |
|---|---|
| Genes evaluados (31) | 16 principales: *TP53*, *MLL/KMT2A*-PTD, *FLT3*, *SF3B1*, *ASXL1*, *CBL*, *DNMT3A*, *ETV6*, *EZH2*, *IDH2*, *KRAS*, *NPM1*, *NRAS*, *RUNX1*, *SRSF2*, *U2AF1*. 15 residuales: *BCOR*, *BCORL1*, *CEBPA*, *ETNK1*, *GATA2*, *GNB1*, *IDH1*, *NF1*, *PHF6*, *PPM1D*, *PRPF8*, *PTPN11*, *SETBP1*, *STAG2*, *WT1* |
| Categorías de riesgo | **6 categorías:** Very Low (VL), Low (L), Moderate Low (ML), Moderate High (MH), High (H), Very High (VH) |
| Restratificación | ~46 % de los pacientes cambian de categoría respecto al IPSS-R |
| Validación | Externa: 754 pacientes japoneses [61]. Cohorte GenoMed4All (2 876 pacientes) [214] [V-RS] |
| Calculadora | [mds-foundation.org/ipss-m](https://www.mds-foundation.org/ipss-m/) |

```mermaid
flowchart LR
    A["Diagnóstico de SMD"] --> B["Obtener:<br>• Cariotipo<br>• NGS (31 genes)<br>• Hemograma"]
    B --> C["Calcular<br>IPSS-M"]
    C --> D{"Categoría<br>IPSS-M"}
    D --> E["VL / L / ML<br>→ Bajo riesgo"]
    D --> F["MH / H / VH<br>→ Alto riesgo"]
    E --> G["Manejo<br>conservador"]
    F --> H["Tratamiento<br>activo ± alo-TPH"]
    
    style E fill:#e8f5e9,stroke:#388e3c
    style F fill:#ffcdd2,stroke:#d32f2f
```

### 6.3 Implicaciones prácticas del IPSS-M

| Categoría IPSS-M | Mediana SG estimada | Conducta general |
|---|---|---|
| Very Low (VL) | 10,6 años | Observación; soporte transfusional si necesario |
| Low (L) | 6,0 años | AEE si anemia sintomática; considerar luspatercept |
| Moderate Low (ML) | 4,6 años | Tratamiento activo según citopenias; evaluar alo-TPH en jóvenes |
| Moderate High (MH) | 2,8 años | Azacitidina; referir a trasplante |
| High (H) | 1,7 años | Azacitidina + evaluación inmediata de alo-TPH |
| Very High (VH) | 1,0 año | Alo-TPH urgente si elegible; azacitidina como puente |

---

## 7. ¿Cuándo tratar?

### SMD de bajo riesgo (IPSS-M VL / L / ML)

- **Observación** si citopenia asintomática leve.
- **Iniciar tratamiento** si:
    - Anemia sintomática o dependencia transfusional.
    - Neutropenia con infecciones recurrentes.
    - Trombocitopenia clínicamente significativa (< 30 × 10⁹/L o sangrado).

### SMD de alto riesgo (IPSS-M MH / H / VH)

- **Tratar al diagnóstico** en la mayoría de los casos.
- **Referir a evaluación de alo-TPH** de forma inmediata.

---

## 8. Algoritmo de tratamiento

### 8.1 SMD de bajo riesgo

```mermaid
flowchart TD
    A["SMD de bajo riesgo<br>(IPSS-M VL/L/ML)"] --> B{"¿del(5q)<br>aislada?"}
    
    B -- Sí --> C["Lenalidomida<br>10 mg/d × 21d c/28d<br>[62]"]
    B -- No --> D{"¿Anemia<br>sintomática?"}
    
    D -- No --> E["Observación<br>+ hemograma c/3-6 meses"]
    D -- Sí --> F{"¿SF3B1 mut<br>o RS ≥ 15 %?"}
    
    F -- Sí --> G["Luspatercept<br>1-1,75 mg/kg SC c/3 sem<br>(primera línea, COMMANDS)<br>[63]"]
    F -- No --> H{"¿EPO sérica<br>< 500 UI/L?"}
    
    H -- Sí --> I["AEE<br>(EPO/darbepoetin)<br>± G-CSF"]
    H -- No --> J["Considerar:<br>• Luspatercept<br>• Hipometilante"]
    
    I --> K{"¿Respuesta<br>tras 3-6 meses?"}
    G --> K
    
    K -- Sí --> L["Continuar<br>tratamiento"]
    K -- No --> M["Segunda línea:<br>• Imetelstat (IMerge) [64]<br>• Luspatercept (si no usado)<br>• Hipometilante oral (decitabina/cedazuridina)"]
    
    style A fill:#e3f2fd,stroke:#1565c0
    style C fill:#fff3e0,stroke:#ef6c00
    style G fill:#e8f5e9,stroke:#2e7d32
    style M fill:#fce4ec,stroke:#c62828
```

### 8.2 SMD de alto riesgo

```mermaid
flowchart TD
    A["SMD de alto riesgo<br>(IPSS-M MH/H/VH)"] --> B{"¿Candidato<br>a alo-TPH?"}
    
    B -- Sí --> C["Azacitidina<br>75 mg/m² SC × 7d c/28d<br>como puente a trasplante<br>[65]"]
    C --> D["Alo-TPH<br>en mejor respuesta"]
    
    B -- No --> E["Azacitidina<br>75 mg/m² SC × 7d c/28d<br>continuar hasta progresión<br>[65]"]
    
    E --> F{"¿Respuesta o<br>estabilidad?"}
    F -- Sí --> G["Continuar<br>azacitidina"]
    F -- No --> H["Ensayo clínico<br>o mejor soporte<br>disponible"]
    
    A --> I{"¿TP53 bialélico?"}
    I -- Sí --> J["Pronóstico muy pobre<br>• Azacitidina ± ensayo clínico<br>• Referir a trasplante<br>si elegible"]
    
    style A fill:#ffcdd2,stroke:#c62828
    style D fill:#e8f5e9,stroke:#2e7d32
    style J fill:#f3e5f5,stroke:#7b1fa2
```

### 8.3 Momento del alo-TPH según IPSS-M [67]

| IPSS-M | Estrategia con mayor sobrevida esperada en el modelo |
|---|---|
| Low / Moderate Low | Diferir el trasplante |
| Moderate High / High / Very High | **Trasplante inmediato** (si es elegible por edad y comorbilidades) |

El sistema de apoyo a la decisión de Tentori et al. (7 118 pacientes, retrospectivo) usa variables clínicas y genómicas del IPSS-M. Frente a una política basada en IPSS-R, el 15 % de los candidatos a trasplante inmediato se beneficiaría de diferirlo y el 19 % de los candidatos a diferirlo, de trasplantarse de inmediato [V-RS] [67].

---

## 9. Fármacos y dosis

### 9.1 SMD de bajo riesgo

| Fármaco | Dosis | Indicación principal | Notas | Verificación |
|---|---|---|---|---|
| **Lenalidomida** | 10 mg VO/d × 21 días cada 28 días | del(5q) aislada | Respuesta eritroide ~67 %; riesgo de neutropenia, vigilar TP53 | [V-RS] [62] |
| **Luspatercept** | 1 mg/kg SC c/3 semanas → titular hasta 1,75 mg/kg | Anemia con RS+ o *SF3B1* mut (primera línea) | COMMANDS: independencia transfusional 58,5 % vs. 31,2 % con EPO | [V-RS] [63] |
| **Epoetina alfa** | 40 000-60 000 UI SC/semana | Anemia sintomática, EPO < 500 UI/L | Respuesta ~40-60 %; evaluar cada 8-12 semanas | [V-RS] |
| **Darbepoetin alfa** | 300 µg SC c/2 semanas o 500 µg SC c/3 semanas | Alternativa a epoetina | Similar eficacia, menor frecuencia de inyección | [V-RS] |
| **Imetelstat** | 7,1 mg/kg IV en 2 h c/4 semanas (ficha técnica; IMerge lo expresa como 7,5 mg/kg de la sal sódica) | Post-fallo de AEE/luspatercept | IMerge fase 3: independencia transfusional 8 sem 39,8 % vs. 15 % placebo; FDA aprobado junio 2024 | [V-RS] [64] |
| **Decitabina/cedazuridina** | 35 mg decitabina + 100 mg cedazuridina VO/d × 5 días c/28 días | Alternativa oral a HMA inyectable | Equivalencia PK con decitabina IV demostrada | [V-RS] |

### 9.2 SMD de alto riesgo

| Fármaco | Dosis | Indicación | Notas | Verificación |
|---|---|---|---|---|
| **Azacitidina** | 75 mg/m² SC (o IV) × 7 días cada 28 días | Estándar de primera línea HR-MDS | Continuar hasta progresión o toxicidad inaceptable; mediana SG ~20-24 meses | [V-RS] [65] |
| **Decitabina** | 20 mg/m² IV × 5 días cada 28 días | Alternativa a azacitidina | Similar eficacia en HR-MDS | [V-RS] |
| **Venetoclax + azacitidina** | Venetoclax 400 mg VO d1-14 + azacitidina estándar | **Investigacional** en HR-MDS | VERONA: no alcanzó endpoint primario de SG (22,2 vs. 21,7 meses); HR 0,91 (IC 95 % 0,73-1,13); mORR 76,2 % vs. 57,7 % | [V-RS] [66] |

---

## 10. Evidencia clave

| Ensayo | Población | Resultado primario | Resultado | Certeza |
|---|---|---|---|---|
| **COMMANDS** (Platzbecker 2023) [63] | LR-MDS, naive a AEE, transfusión-dependiente, EPO < 500 (con o sin RS) | IT ≥ 12 sem + ↑Hb ≥ 1,5 g/dL (análisis interino) | Luspatercept 59 % vs. epoetina 31 % (p < 0,0001) | Alta (fase 3, aleatorizado, abierto) |
| **IMerge** (Platzbecker, Lancet 2023) [64] | LR-MDS, post-AEE, transfusion-dependent | IT ≥ 8 semanas | Imetelstat 39,8 % vs. placebo 15 % (p < 0,001); FDA junio 2024 | Alta (fase 3, doble ciego) |
| **AZA-001** (Fenaux 2009) [65] | HR-MDS, IPSS Int-2/High | SG | Azacitidina 24,5 meses vs. CCR 15 meses (p = 0,0001); primer fármaco que mejoró SG en HR-MDS | Alta (fase 3) |
| **VERONA** (presentado en SOHO 2025; 509 pacientes) [66] | HR-MDS, primera línea | SG | Venetoclax + aza 22,2 m vs. placebo + aza 21,7 m (HR 0,91; p = 0,38); mORR 76 % vs. 58 % | Fase 3, doble ciego, **sin publicación en revista encontrada en PubMed** — endpoint no alcanzado |
| **GenoMed4All** (validación IPSS-M) [214] | 2 876 pacientes SMD | Validación del IPSS-M | Mejor discriminación que IPSS-R | Validación externa |
| **DSS/TPH** (Tentori, JCO 2024) [67] | 7 118 pacientes | Momento óptimo del alo-TPH | Cambia la indicación respecto a IPSS-R en una proporción relevante | Retrospectivo |

---

## 11. Seguridad y soporte

### Manejo de citopenias

| Problema | Manejo |
|---|---|
| **Anemia transfusion-dependiente** | Transfusión GR; quelación de hierro si ferritina > 1 000 ng/mL o > 20 unidades GR (deferasirox 14-28 mg/kg/d VO) |
| **Neutropenia grave con infección** | G-CSF terapéutico; antibióticos empíricos según protocolo de neutropenia febril |
| **Trombocitopenia grave** | Transfusión de plaquetas si < 10 × 10⁹/L o sangrado activo; antifibrinolíticos (ácido tranexámico) |

### Quelación de hierro

| Indicación | Fármaco | Dosis |
|---|---|---|
| Ferritina > 1 000 ng/mL + expectativa de vida > 1 año + LR-MDS | **Deferasirox** | 14 mg/kg/d (comprimido recubierto) VO |
| Alternativa | **Deferoxamina** | 25-50 mg/kg/d SC en infusión 8-12 h, 5-7 días/semana |

### Toxicidades específicas de fármacos

| Fármaco | Toxicidad a monitorizar |
|---|---|
| Lenalidomida | Neutropenia, trombocitopenia, rash, TVP (considerar profilaxis) |
| Luspatercept | Hipertensión, fatiga, eventos tromboembólicos (poco frecuentes) |
| Imetelstat | Citopenias (grado 3-4 en IMerge: neutropenia 68 %, trombocitopenia 62 %), hepatotoxicidad |
| Azacitidina | Citopenias, náuseas, reacción en sitio de inyección, fatiga |
| Venetoclax | Citopenias prolongadas, infecciones oportunistas (profilaxis anti-TLS en LMA, precaución en SMD) |

---

## 12. Seguimiento y criterios de respuesta

### Criterios de respuesta IWG 2023 (SMD de alto riesgo) [215]

| Respuesta | Definición |
|---|---|
| **Remisión completa (RC)** | Blastos MO < 5 % (puede persistir displasia); Hb ≥ 10 g/dL, plaquetas ≥ 100, ANC ≥ 1,0 × 10⁹/L, blastos SP 0 %. Evaluable si el basal era ≥ 5 % |
| **RC equivalente** | Basal < 5 % de blastos: umbrales de RC más desaparición de las alteraciones citogenéticas basales |
| **RC con recuperación limitada (CRL)** | Cumple el umbral de RC en 1 o 2 líneas, no en las 3 (provisional) |
| **RC con recuperación parcial (CRh)** | Blastos < 5 %; plaquetas ≥ 50 y ANC ≥ 0,5 × 10⁹/L (provisional) |
| **Respuesta parcial** | Criterios de RC, pero blastos MO bajan ≥ 50 % y siguen ≥ 5 % |
| **Mejoría hematológica (HI)** | Según criterios IWG 2018 (HI-E, HI-P, HI-N) |

IWG 2023 **eliminó la "RC medular"**.

### Calendario de seguimiento

| Período | Evaluación |
|---|---|
| Cada 1-3 meses (en tratamiento activo) | Hemograma, frotis, bioquímica |
| Cada 3-6 meses (LR-MDS en observación) | Hemograma, ferritina si transfusiones |
| Cada 3-6 meses o según indicación | Aspirado/biopsia MO (evaluar respuesta o progresión) |
| Anualmente o ante cambios clínicos | Repetir citogenética y/o NGS si sospecha de evolución clonal |

---

## 13. Situaciones especiales

### 13.1 MDS con *TP53* bialélico (MDS-biTP53) [59]

- **Pronóstico muy pobre**: mediana SG ~6-12 meses, resistencia a quimioterapia convencional [PV].
- Definido por ≥ 2 mutaciones de *TP53* o 1 mutación con pérdida de la otra copia.
- Azacitidina: respuestas poco duraderas [PV].
- **Alo-TPH inmediato** si elegible (supervivencia post-TPH sigue siendo pobre: ~20 % a 2 años).
- **Eprenetapopt + azacitidina**: el ensayo de fase 3 **no alcanzó** su objetivo primario (RC 33 % vs. 22 % con azacitidina sola; p = 0,13; comunicado del patrocinador, 2020).
- Ensayos clínicos son la mejor opción cuando disponibles.

### 13.2 SMD relacionado con terapia (t-MDS)

- Antecedente de quimioterapia (alquilantes, inhibidores de topoisomerasa II) o radioterapia.
- Mayor frecuencia de cariotipo complejo, mutaciones de *TP53*.
- Manejo similar al SMD *de novo* según riesgo, pero pronóstico generalmente peor.
- Considerar alo-TPH precoz si elegible.

### 13.3 SMD hipoplásico

- Celularidad medular ≤ 25 % (ajustada por edad); diagnóstico diferencial con aplasia medular.
- Puede responder a **inmunosupresión** (ATG + ciclosporina) de forma similar a la aplasia medular [53].
- Buscar clon HPN por citometría de flujo.

---

## 14. Puntos clave para residentes e internos

!!! abstract "Para llevar"
    1. **Siempre solicitar NGS y cariotipo al diagnóstico** de SMD — sin ellos no puedes clasificar (OMS 2022) ni estratificar (IPSS-M).
    2. **IPSS-M > IPSS-R**: el IPSS-M restratifica a ~46 % de los pacientes; usar la calculadora online.
    3. **MDS-biTP53** es una entidad aparte de mal pronóstico que requiere referencia inmediata a trasplante.
    4. **Luspatercept** es primera línea en LR-MDS con RS+/*SF3B1* mut (COMMANDS); **imetelstat** es opción post-AEE (IMerge, FDA 2024).
    5. **Azacitidina** sigue siendo el estándar en HR-MDS; venetoclax + aza **no mejoró SG** (VERONA).
    6. **Alo-TPH** es la única terapia curativa; la decisión se apoya en IPSS-M y DSS.
    7. **Quelación de hierro** en pacientes con LR-MDS, ferritina > 1 000 y expectativa de vida razonable.
    8. **GES Chile**: no asumir cobertura por el problema 45 (leucemia); el SMD no figura en el listado revisado. Confirmar [PV].

---

## 15. Autoevaluación

??? question "1. ¿Cuál es la principal innovación de la clasificación OMS 2022 para los SMD?"
    Prioriza la **genética sobre la morfología**, definiendo entidades específicas por *del(5q)*, mutación de *SF3B1* y *TP53* bialélico [59].

??? question "2. Un paciente con SMD de bajo riesgo, SF3B1 mutado y anemia dependiente de transfusiones: ¿cuál es la primera línea?"
    **Luspatercept** 1 mg/kg SC cada 3 semanas (titular hasta 1,75 mg/kg). Basado en el ensayo COMMANDS, que demostró superioridad sobre epoetina en independencia transfusional (59 % vs. 31 %) [63].

??? question "3. ¿Qué diferencia tiene el IPSS-M respecto al IPSS-R?"
    El IPSS-M incorpora **31 genes mutacionales** además de los parámetros hematológicos y citogenéticos. Define 6 categorías de riesgo (en vez de 5) y restratifica a ~46 % de los pacientes. C-index de 0,81 vs. 0,74 del IPSS-R [61].

??? question "4. ¿Por qué es relevante el estudio VERONA?"
    Porque venetoclax + azacitidina **no alcanzó el endpoint primario de SG** en HR-MDS (22,2 vs. 21,7 meses), a diferencia de su éxito en LMA. Esto confirma que azacitidina sola sigue siendo el estándar en HR-MDS [66].

??? question "5. ¿Cuándo se debe referir a alo-TPH según el IPSS-M?"
    En categorías **Moderate High, High y Very High** se recomienda **trasplante inmediato** si el paciente es elegible. La herramienta DSS (Tentori, JCO 2024) ayuda a integrar el IPSS-M con comorbilidades para esta decisión [67].

---

## 16. Referencias de esta página

→ Ver numeración completa en [Referencias verificadas](../referencias.md).

| Ref. | Cita abreviada | Verificación |
|---|---|---|
| [59] | Khoury JD, et al. WHO 5th ed classification of haematolymphoid tumours: myeloid and histiocytic/dendritic neoplasms. *Leukemia* 2022. | [V-RS] |
| [60] | Arber DA, et al. International Consensus Classification of myeloid neoplasms and acute leukemias. *Blood* 2022. | [V-RS] |
| [61] | Bernard E, et al. Molecular International Prognostic Scoring System for myelodysplastic syndromes. *NEJM Evid* 2022. | [V-RS] |
| [62] | List A, et al. Lenalidomide in the myelodysplastic syndrome with chromosome 5q deletion (MDS-003). *N Engl J Med* 2006. | [V-RS] |
| [63] | Platzbecker U, et al. Luspatercept for anaemia in lower-risk myelodysplastic syndromes (COMMANDS). *Lancet* 2023. | [V-RS] |
| [64] | Platzbecker U, et al. Imetelstat in transfusion-dependent lower-risk myelodysplastic syndromes (IMerge). *Lancet* 2023. | [V-RS] |
| [65] | Fenaux P, et al. Efficacy of azacitidine compared with conventional care in higher-risk MDS (AZA-001). *Lancet Oncol* 2009. | [V-RS] |
| [66] | VERONA: AbbVie, comunicado del 16-06-2025; presentación en SOHO 2025 (Garcia-Manero). | [PV] |
| [67] | Tentori CA, et al. Optimal timing of allogeneic HSCT in MDS. *J Clin Oncol* 2024. | [V-RS] |
| [214] | Sauta E, et al. Real-world validation of the IPSS-M. *J Clin Oncol* 2023. | [V-RS] |
| [215] | Zeidan AM, et al. IWG 2023 response criteria for higher-risk MDS. *Blood* 2023. | [V-RS] |
| [21] | Minsal Chile. GES problema N.° 45 "Leucemia en personas de 15 años y más". | Lectura parcial |
| [53] | Kulasekararaj A, et al. BSH guidelines for diagnosis and management of adult aplastic anaemia. *Br J Haematol* 2024. | [V-RS] |

---

## 17. Pendientes

- [ ] Confirmar disponibilidad de imetelstat en Chile (CENABAST/ISP).
- [ ] Agregar datos de supervivencia post-TPH en MDS-biTP53 cuando se publique serie chilena.
- [ ] Buscar la publicación completa de VERONA.
- [ ] Confirmar cobertura GES del SMD en el decreto vigente.
- [ ] Incorporar nuevas guías NCCN MDS 2026 cuando se publiquen.
