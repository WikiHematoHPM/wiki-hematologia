# Urgencias hematológicas

!!! info "Ficha de la página"
    **Última revisión:** 2026-12-30 · **Fuente base:** Cairo & Bishop 2004 (clasificación lisis tumoral) [111], Howard, Jones & Pui, NEJM 2011 (lisis tumoral) [112], Giammarco et al. 2017 (leucostasis) [113], Taplitz et al. ASCO/IDSA 2018 (neutropenia febril) [114], Holcomb et al. PROPPR 2015 (transfusión masiva) [115], Cannon, NEJM 2018 (shock hemorrágico) [116], guía BCSH de lisis tumoral 2015 [225], guía IDSA de neutropenia febril [226], guía europea de hemorragia traumática, 6.ª ed. 2023 [227] · **Alcance:** reconocimiento y manejo inicial de las urgencias hematológicas más frecuentes: neutropenia febril, síndrome de lisis tumoral, leucostasis/hiperleucocitosis y hemorragia crítica/transfusión masiva. La CID se desarrolla en detalle en [Hemostasia y trombosis](../benigna/hemostasia-trombosis.md) y no se repite aquí.

---

## Apunte visual

![Apunte visual: Síndrome de lisis tumoral](../img/apuntes/urg-1-lisis.png){ width="660" }

[Descargar en PNG](../img/apuntes/urg-1-lisis.png){ download }

![Apunte visual: Leucostasis](../img/apuntes/urg-2-leucostasis.png){ width="660" }

[Descargar en PNG](../img/apuntes/urg-2-leucostasis.png){ download }

![Apunte visual: Neutropenia febril](../img/apuntes/urg-3-neutropenia.png){ width="660" }

[Descargar en PNG](../img/apuntes/urg-3-neutropenia.png){ download }

![Apunte visual: Hemorragia crítica](../img/apuntes/urg-4-hemorragia.png){ width="660" }

[Descargar en PNG](../img/apuntes/urg-4-hemorragia.png){ download }

---

## 1 · Resumen rápido

1. La **neutropenia febril** (RAN < 0,5 × 10⁹/L + fiebre) requiere hemocultivos y antibióticos empíricos de amplio espectro dentro de **1 hora** (ASCO) a **2 horas** (IDSA) desde el triaje (se recomienda no superar 1 hora); la estratificación de riesgo (MASCC, CISNE) decide manejo ambulatorio vs. hospitalario [114][226].
2. El **síndrome de lisis tumoral (SLT)** se define por criterios de laboratorio (Cairo-Bishop: ≥ 2 de hiperK, hiperfosfatemia, hipocalcemia, hiperuricemia) y se vuelve "clínico" si se agrega daño de órgano (IRA, arritmia, convulsión, muerte súbita) [111][112].
3. **Rasburicasa** degrada el ácido úrico existente y actúa en minutos a horas; **alopurinol** solo previene la formación de ácido úrico nuevo — no deben combinarse porque alopurinol reduce la eficacia de rasburicasa, y rasburicasa está contraindicada en déficit de G6PD [112].
4. La **hiperleucocitosis** (leucocitos > 100.000/µL) se vuelve **leucostasis** cuando hay daño de órgano sintomático (más frecuente cerebro y pulmón); es más común y grave en LMA que en LLA, y constituye una emergencia médica que requiere citorreducción urgente [113].
5. La leucaféresis en leucostasis tiene rol **individualizado (categoría ASFA III)** y **nunca debe retrasar** el inicio de la quimioterapia definitiva [113] — ver también [Medicina transfusional § 6](medicina-transfusional.md#6-aferesis-terapeutica).
6. En hemorragia crítica, la evidencia actual **no respalda** la razón fija 1:1:1 (GR:plasma:plaquetas) sobre 2:1:1; el consenso vigente es resucitación por razón (≤ 2:1:1) hasta disponer de laboratorio, luego transición a resucitación hemostática guiada por metas (reponer fibrinógeno si ≤ 1,5 g/L) [115][116][227]; en trauma, ácido tranexámico dentro de las primeras 3 horas [227][228].
7. La **CID** se trata siempre de la causa subyacente, con score ISTH 2025 para estratificar fase — contenido completo en [Hemostasia y trombosis § 5.3 y § 8.2](../benigna/hemostasia-trombosis.md).

---

## 2 · Síndrome de lisis tumoral (SLT)

### 2.1 Definición y criterios de Cairo-Bishop

El SLT describe las alteraciones metabólicas que ocurren por la destrucción rápida de células tumorales tras iniciar terapia citotóxica, con liberación abrupta de iones intracelulares, ácidos nucleicos y proteínas al espacio extracelular [111].

**SLT de laboratorio** = neoplasia + ≥ 2 de los siguientes, dentro de 3 días antes o 7 días después de iniciar tratamiento [111][112]:

| Parámetro | Criterio |
|---|---|
| Potasio | ≥ 6,0 mmol/L, o aumento ≥ 25 % desde basal |
| Fósforo | ≥ 1,45 mmol/L (≥ 4,5 mg/dL; ≥ 6,5 mg/dL en niños), o aumento ≥ 25 % |
| Calcio | ≤ 1,75 mmol/L (≤ 7 mg/dL), o disminución ≥ 25 % |
| Ácido úrico | ≥ 8 mg/dL (≥ 476 µmol/L), o aumento ≥ 25 % |

**SLT clínico** = SLT de laboratorio + ≥ 1 de: creatinina ≥ 1,5 × LSN, arritmia cardíaca, muerte súbita, convulsión [111][112].

### 2.2 Factores de riesgo

- Alta carga tumoral: LDH > 1.500 UI/L, leucocitos ≥ 50 × 10⁹/L, enfermedad voluminosa (> 10 cm)
- Infiltración de médula ósea, bazo o hígado
- Tumores altamente quimiosensibles: **leucemia aguda, linfoma de Burkitt, LNH de alto grado** — más frecuente en estas entidades; raro en tumores sólidos [112]
- Disfunción renal basal o uso de nefrotóxicos

### 2.3 Algoritmo de prevención y tratamiento

```mermaid
flowchart TD
    A["Neoplasia que iniciará tratamiento<br/>(o con lisis espontánea)"] --> T{"¿Ya hay SLT<br/>de laboratorio o clínico?"}
    T -->|"Sí"| G["Rasburicasa + hidratación IV<br/>+ monitoreo intensivo"]
    T -->|"No"| B{"Estratificar riesgo"}
    B -->|"Bajo"| C["Hidratación + monitoreo<br/>clínico-laboratorio"]
    B -->|"Intermedio"| F["Hidratación + alopurinol"]
    B -->|"Alto"| R["Hidratación + rasburicasa<br/>profiláctica"]
    G --> H{"¿Hiperkalemia o hiperfosfatemia<br/>refractaria, oliguria<br/>o sobrecarga?"}
    H -->|"Sí"| I["Diálisis / terapia de<br/>reemplazo renal"]
    H -->|"No"| J["Continuar monitoreo"]

    style A fill:#2c3e50,color:#fff
    style G fill:#c0392b,color:#fff
    style R fill:#c0392b,color:#fff
    style I fill:#8e44ad,color:#fff
```

La guía BCSH recomienda ofrecer **rasburicasa profiláctica a los pacientes de alto riesgo**, independiente del ácido úrico basal, y evitarla en déficit de G6PD (usar hidratación y alopurinol) [225].

| Fármaco | Cómo usarlo | Precauciones |
|---|---|---|
| Alopurinol | Profilaxis en riesgo intermedio; inhibe la formación de ácido úrico nuevo | No disminuye el ya formado; ajustar en falla renal [112] |
| Rasburicasa | Dosis de ficha técnica 0,2 mg/kg/día IV; en adultos, la BCSH admite una dosis única fija de 3 mg fuera de ficha, con control de ácido úrico y repetición si es necesario [225] | Contraindicada en déficit de G6PD; no asociar alopurinol [112][225]. Tomar el ácido úrico de control en tubo refrigerado en hielo [PV] |

!!! warning "Calcio solo si hay síntomas"
    La hipocalcemia **asintomática no se trata**. Si es sintomática (arritmia, convulsión, tetania), usar la dosis mínima de calcio que controle los síntomas: el exceso favorece el depósito de fosfato de calcio y el daño renal [112].

### 2.4 Hidratación

En los pacientes de mayor riesgo, hidratación IV de **2.500-3.000 mL/m²/día**, con meta de diuresis ≥ 2 mL/kg/h, ajustada a la función cardíaca y renal (diurético de asa si la diuresis es baja y no hay hipovolemia). **No se recomienda alcalinizar la orina**, sobre todo si se usa rasburicasa [112].

---

## 3 · Leucostasis e hiperleucocitosis

### 3.1 Definiciones

- **Hiperleucocitosis**: leucocitos > 100.000/µL en sangre periférica; ocurre en ~10 % de los pacientes con LMA [113].
- **Leucostasis**: hiperleucocitosis sintomática con daño de órgano — más frecuentemente cerebro (hemorragia intracraneal) y pulmón (insuficiencia respiratoria). Es una **emergencia médica** [113].

Es más frecuente y grave en **LMA** que en LLA, y rara en leucemias crónicas. Sin reconocimiento y tratamiento oportuno, la mortalidad precoz puede llegar a 40 % [113].

### 3.2 Manejo

```mermaid
flowchart TD
    A["Leucocitos > 100.000/µL<br/>+ síntomas de órgano<br/>(SNC, pulmón)"] --> B["Medidas de soporte<br/>inmediatas"]
    B --> C["Control de balance hídrico"]
    B --> D["Prevenir y tratar SLT<br/>(sin alcalinizar la orina)"]
    B --> E["Evaluar CID concomitante"]

    A --> F["Citorreducción urgente"]
    F --> G["Quimioterapia de inducción<br/>o hidroxiurea como puente"]
    F --> H["Leucaféresis<br/>(categoría ASFA III —<br/>individualizada)"]

    H -.->|"No debe retrasar"| G

    style A fill:#c0392b,color:#fff
    style G fill:#27ae60,color:#fff
```

El rol de la leucaféresis es **controvertido** y no está definitivamente establecido; ASFA 2023 la categoriza como individualizada (categoría III) [109][113]. Debe evaluarse concurrentemente la presencia de **SLT y CID**, complicaciones frecuentemente asociadas a hiperleucocitosis [113].

Mientras no se logre la citorreducción, evitar lo que aumente la viscosidad sanguínea: transfusiones de glóbulos rojos no imprescindibles y diuréticos [232] [PV].

---

## 4 · Neutropenia febril

### 4.1 Definición y contexto

Esta sección complementa el contenido ya disponible en [Citopenias y estudio inicial § 5.3](../benigna/citopenias-estudio-inicial.md#53-enfoque-de-neutropenia), que resume la urgencia de reconocimiento; aquí se detalla la estratificación de riesgo y el flujo de manejo según la guía conjunta ASCO/IDSA 2018 [114].

**Definición** (IDSA) [226]:

- **Fiebre**: temperatura oral única ≥ 38,3 °C, o ≥ 38,0 °C sostenida durante 1 hora.
- **Neutropenia**: RAN < 0,5 × 10⁹/L, o que se espera que baje de 0,5 × 10⁹/L en las próximas 48 horas.

### 4.2 Estratificación de riesgo

| Herramienta | Uso | Interpretación |
|---|---|---|
| **MASCC** (Multinational Association for Supportive Care in Cancer) | Puntaje máximo 26 | ≥ 21 = bajo riesgo (candidato a manejo ambulatorio) |
| **CISNE** (Clinical Index of Stable Febrile Neutropenia) | Para pacientes clínicamente estables al ingreso | 0 = bajo riesgo; 1–2 = intermedio; ≥ 3 = alto riesgo |

Criterios adicionales de alto riesgo: comorbilidad o inestabilidad clínica, neutropenia profunda prolongada esperada (RAN ≤ 100/µL por ≥ 7 días) [114].

### 4.3 Flujo de manejo inicial

```mermaid
flowchart TD
    A["Fiebre + RAN < 0,5 × 10⁹/L"] --> B["Evaluación en < 15 min desde triaje"]
    B --> C["Hemocultivos:<br/>mínimo 2 sets<br/>(1 periférico + 1 de catéter central)"]
    C --> D["Primera dosis de antibiótico empírico<br/>de amplio espectro<br/>< 1 h (ASCO) / < 2 h (IDSA)"]
    D --> E{"Estratificación de riesgo<br/>(MASCC / CISNE)"}

    E -->|"Bajo riesgo +<br/>criterios psicosociales/logísticos"| F["Candidato a manejo<br/>ambulatorio"]
    E -->|"Alto riesgo o<br/>no cumple criterios"| G["Hospitalización"]

    G --> J["Betalactámico antipseudomónico IV<br/>y reevaluación clínica"]
    J --> H{"¿Fiebre persistente o recurrente<br/>a los 4-7 días y neutropenia<br/>esperada > 7 días?"}
    H -->|"Sí"| I["Considerar antifúngico<br/>empírico y estudio dirigido"]

    style A fill:#c0392b,color:#fff
    style D fill:#e67e22,color:#fff
    style F fill:#27ae60,color:#fff
```

### 4.4 Antibiótico empírico

| Situación | Esquema |
|---|---|
| Alto riesgo (hospitalizado) | Monoterapia IV con betalactámico antipseudomónico: **cefepime**, **piperacilina-tazobactam** o **carbapenem** (meropenem, imipenem-cilastatina) [226] |
| Vancomicina | **No de rutina**: agregar si hay inestabilidad hemodinámica, neumonía radiológica, sospecha de infección grave de catéter, infección de piel o partes blandas, o colonización por SAMR o enterococo resistente [226] |
| Bajo riesgo ambulatorio (vía oral) | Fluoroquinolona + amoxicilina/ácido clavulánico (clindamicina si hay alergia a penicilina); no usar si recibía profilaxis con fluoroquinolona [114] |

La elección final debe seguir la epidemiología local y las colonizaciones previas del paciente.

### 4.5 Manejo ambulatorio de bajo riesgo

Requiere, además del puntaje de riesgo favorable, criterios psicosociales y logísticos (p. ej., residencia a ≤ 1 hora o ≤ 30 millas del centro, acceso a cuidador y a atención de urgencia). La primera dosis se administra en el centro y se observa al paciente **al menos 4 horas** antes del alta. Quienes no defervescen tras 2-3 días deben reevaluarse para hospitalización [114]. CISNE está pensado para tumores sólidos en pacientes estables; no usarlo para decidir el alta en neoplasias hematológicas agudas [114].

---

## 5 · Coagulación intravascular diseminada (CID)

La CID se desarrolla en profundidad —incluido el score ISTH 2025, la clasificación por fases (pre-CID, fase temprana/SIC, CID abierta) y el algoritmo de tratamiento por fase— en [Hemostasia y trombosis § 5.3 (diagnóstico) y § 8.2 (algoritmo de tratamiento)](../benigna/hemostasia-trombosis.md). Como regla general en el contexto de urgencia: el tratamiento de la CID es **siempre el de la causa subyacente** (sepsis, leucemia promielocítica aguda, trauma, complicación obstétrica), con soporte hemostático dirigido por laboratorio en caso de sangrado activo.

---

## 6 · Hemorragia crítica y protocolo de transfusión masiva

### 6.1 Terminología y contexto

El término está evolucionando de "protocolo de transfusión masiva" (MTP) a **"protocolo de hemorragia masiva" (MHP)**, para enfatizar aspectos de control de la hemorragia más allá de la sola transfusión [115][116]. La hemorragia mayor suele definirse localmente como sangrado que probablemente requerirá ≥ 10 unidades de GR en 24 horas.

### 6.2 Evidencia sobre razones de componentes — PROPPR

El ensayo PROPPR (680 pacientes con trauma grave) comparó razones de GR:plasma:plaquetas de 1:1:1 vs. 1:1:2 y **no encontró diferencias significativas** en mortalidad a 24 horas (12,7 % vs. 17,0 %) ni a 30 días (22,4 % vs. 26,1 %). El grupo 1:1:1 tuvo menor muerte por exanguinación (9,2 % vs. 14,6 %) y mayor logro de hemostasia (86 % vs. 78 %), sin aumento de complicaciones a pesar de recibir más plasma y plaquetas [115].

**Interpretación práctica**: PROPPR no demostró que 1:1:1 sea superior a 2:1:1 (GR:plasma:plaquetas) en mortalidad global, pero la razón más rica en plasma y plaquetas logró más hemostasia y menos muertes por exanguinación [115]. La guía europea usa como estrategia inicial fibrinógeno (concentrado o crioprecipitado) más GR, o plasma:GR de **al menos 1:2** [227].

### 6.3 Flujo de activación y transición a resucitación guiada

```mermaid
flowchart TD
    A["Hemorragia crítica"] --> B["Activar protocolo de<br/>hemorragia masiva (MHP)<br/>y controlar el foco"]
    B --> T["Trauma o posparto:<br/>ácido tranexámico precoz<br/>(< 3 h)"]
    B --> C["Resucitación por razón<br/>GR:plasma:plaquetas ≤ 2:1:1<br/>(hasta disponer de laboratorio)"]
    C --> D["Laboratorio repetido: hemograma,<br/>fibrinógeno, coagulación,<br/>calcio iónico, viscoelásticos"]
    D --> E{"¿Fibrinógeno<br/>≤ 1,5 g/L?"}
    E -->|"Sí"| F["Concentrado de fibrinógeno<br/>o crioprecipitado (3-4 g)"]
    E -->|"No"| G["Resucitación<br/>guiada por metas"]
    F --> G

    style A fill:#c0392b,color:#fff
    style B fill:#e67e22,color:#fff
    style G fill:#27ae60,color:#fff
```

### 6.4 Metas y dosis (guía europea de trauma) [227]

| Componente | Meta o dosis |
|---|---|
| Ácido tranexámico | 1 g IV en 10 min, luego 1 g en 8 h; iniciar antes de 3 horas del trauma [227][228] |
| Hemoglobina | 7-9 g/dL (el traumatismo craneal puede requerir otra meta) |
| Fibrinógeno | Reponer si ≤ 1,5 g/L; dosis inicial 3-4 g (15-20 U de crioprecipitado) |
| Plaquetas | > 50 × 10⁹/L; > 100 × 10⁹/L si hay traumatismo craneoencefálico |
| Calcio iónico | 1,1-1,3 mmol/L; corregir con cloruro de calcio |
| Temperatura | Evitar y corregir la hipotermia |

### 6.5 Paciente anticoagulado con sangrado que amenaza la vida [227]

| Anticoagulante | Reversión |
|---|---|
| Antagonista de vitamina K | Concentrado de complejo protrombínico (CCP) 4 factores, 25-50 U/kg según INR, + vitamina K1 5-10 mg IV |
| Apixabán, rivaroxabán, edoxabán | CCP 25-50 U/kg |
| Dabigatrán | Idarucizumab 5 g IV |

!!! warning "Andexanet alfa"
    La guía europea de 2023 lo sugería para apixabán y rivaroxabán, pero AstraZeneca dejó de comercializarlo en Estados Unidos desde el 22-12-2025 por riesgo trombótico [233]. Antes de considerarlo, verificar su situación y disponibilidad local.

### 6.6 Consideraciones por escenario clínico

- **Trauma**: escenario de la mayoría de la evidencia (PROPPR, CRASH-2). CRASH-2 mostró menor mortalidad con ácido tranexámico (14,5 % vs. 16,0 %) [228].
- **Hemorragia posparto**: ácido tranexámico 1 g IV lo antes posible, con segunda dosis si el sangrado continúa a los 30 minutos o recurre en 24 horas; el beneficio se concentra en las primeras 3 horas [230]. Los umbrales de fibrinógeno difieren de los de trauma.
- **Hemorragia digestiva**: **no usar ácido tranexámico** fuera de ensayos: HALT-IT no redujo la muerte por hemorragia y aumentó los eventos tromboembólicos venosos [229].
- **Hemorragia variceal** (Baveno VII) [231]: transfusión restrictiva (Hb 7-8 g/dL); **no se recomienda plasma fresco** (no corrige la coagulopatía y puede empeorar la hipertensión portal) ni ácido tranexámico o factor VIIa; el INR no refleja la hemostasia en la hepatopatía avanzada. Corregir plaquetas o fibrinógeno solo caso a caso si no se controla el sangrado, sin un umbral validado. El tratamiento se centra en reducir la presión portal.

!!! warning "Evitar errores comunes"
    No sobrecargar con cristaloides (diluye los factores y empeora la coagulopatía), corregir activamente la hipotermia y no esperar el resultado del laboratorio para iniciar la resucitación por razón en quien sangra activamente [116][227].

---

## 7 · Algoritmo integrado: reconocimiento de la urgencia hematológica

```mermaid
flowchart TD
    A["Paciente con neoplasia hematológica<br/>o citopenia grave + deterioro agudo"] --> B{"¿Fiebre +<br/>neutropenia?"}
    B -->|"Sí"| C["Neutropenia febril<br/>→ hemocultivos + ATB < 1 h"]

    A --> D{"¿Hiperuricemia/<br/>hiperK/hipoCa tras<br/>inicio de tratamiento?"}
    D -->|"Sí"| E["Síndrome de lisis tumoral<br/>→ hidratación + alopurinol/rasburicasa"]

    A --> F{"¿Leucocitos > 100.000/µL<br/>+ síntomas SNC/pulmón?"}
    F -->|"Sí"| G["Leucostasis<br/>→ citorreducción urgente"]

    A --> H{"¿Sangrado, plaquetas/TP/TTPA<br/>alterados, fibrinógeno bajo?"}
    H -->|"Sí"| I["CID — ver página dedicada<br/>de Hemostasia y trombosis"]

    A --> J{"¿Hemorragia activa<br/>que amenaza la vida?"}
    J -->|"Sí"| K["Hemorragia crítica<br/>→ activar MHP"]

    style A fill:#2c3e50,color:#fff
    style C fill:#c0392b,color:#fff
    style E fill:#c0392b,color:#fff
    style G fill:#c0392b,color:#fff
    style I fill:#c0392b,color:#fff
    style K fill:#c0392b,color:#fff
```

---

## 8 · Evidencia clave

| Fuente | Aporte principal | Ref |
|---|---|---|
| Cairo & Bishop, Br J Haematol 2004 | Clasificación y sistema de recomendaciones del síndrome de lisis tumoral | [111] |
| Howard, Jones & Pui, NEJM 2011 | Revisión integral de fisiopatología, riesgo y manejo del SLT | [112] |
| Giammarco et al., Expert Rev Hematol 2017 | Manejo de hiperleucocitosis y leucostasis como emergencia médica | [113] |
| Taplitz et al., ASCO/IDSA 2018 (JCO) | Estratificación de riesgo y manejo ambulatorio/hospitalario de neutropenia febril | [114] |
| Holcomb et al., PROPPR, JAMA 2015 | Ensayo aleatorizado: razón 1:1:1 vs. 1:1:2 de componentes en trauma grave | [115] |
| Cannon, NEJM 2018 | Revisión de shock hemorrágico y resucitación con control de daño | [116] |
| Jones et al., guía BCSH 2015 | Prevención y tratamiento del SLT en neoplasias hematológicas | [225] |
| Freifeld et al., IDSA | Definiciones y antibiótico empírico en neutropenia febril | [226] |
| Rossaint et al., guía europea 2023 | Metas y dosis en hemorragia traumática | [227] |
| CRASH-2, HALT-IT, WOMAN | Ensayos de ácido tranexámico en trauma, hemorragia digestiva y posparto | [228]-[230] |

---

## 9 · Seguridad

- **SLT**: no combinar alopurinol y rasburicasa (reduce eficacia de rasburicasa); confirmar estado de G6PD antes de rasburicasa cuando sea posible, dado el riesgo de hemólisis [112][225].
- **Leucostasis**: la leucaféresis no debe retrasar el inicio de quimioterapia definitiva — es una medida puente, no el tratamiento principal [113].
- **Neutropenia febril**: el retraso en la primera dosis de antibiótico es una variable modificable y crítica: priorizarla sobre los estudios no urgentes (tomar hemocultivos sin retrasarla) [114][226].
- **Hemorragia crítica**: evitar hipotermia, acidosis y exceso de cristaloides (la "tríada letal" junto con la coagulopatía); vigilar calcio ionizado durante transfusión masiva por quelación con citrato [116].

---

## 10 · Puntos clave para el residente

!!! success "Lo esencial"

    1. En fiebre + RAN < 0,5 × 10⁹/L, el tiempo hasta antibiótico es crítico: no esperes resultados de laboratorio para iniciar [114][226].
    2. El SLT se diagnostica con criterios objetivos (Cairo-Bishop) y su prevención (hidratación + alopurinol o rasburicasa según riesgo) es más efectiva que su tratamiento una vez establecido el daño renal [111][112].
    3. Rasburicasa y alopurinol **no se combinan**; rasburicasa está contraindicada en déficit de G6PD [112].
    4. Hiperleucocitosis ≠ leucostasis: la segunda requiere síntomas de daño de órgano y es la que define la urgencia — actúa con citorreducción urgente, no solo con leucaféresis [113].
    5. En hemorragia crítica, no existe evidencia sólida de que 1:1:1 sea superior a 2:1:1; lo esencial es activar el protocolo temprano, no demorar por esperar razones "perfectas" [115][116]. En trauma, no olvides el ácido tranexámico antes de 3 horas [227].
    6. La CID no se repite aquí: revisa el score ISTH 2025 y el algoritmo de tratamiento por fase en [Hemostasia y trombosis](../benigna/hemostasia-trombosis.md).

---

## 11 · Autoevaluación

??? question "Caso 1 — SLT en linfoma de Burkitt"
    Paciente con linfoma de Burkitt, LDH 2.200 UI/L, inicia quimioterapia de inducción. A las 24 horas: K 6,2 mmol/L, ácido úrico 9,5 mg/dL, creatinina 1,8 × basal. ¿Es SLT de laboratorio o clínico?

    **Respuesta**: SLT **clínico**. Cumple ≥ 2 criterios de laboratorio (K ≥ 6,0 y ácido úrico ≥ 8 mg/dL) y además creatinina ≥ 1,5 × LSN, lo que lo clasifica como SLT clínico según Cairo-Bishop [111][112]. Requiere manejo urgente: hidratación, rasburicasa (ácido úrico ya elevado con IRA) y evaluación de necesidad de diálisis si progresa la hiperkalemia.

??? question "Caso 2 — Leucostasis en LMA"
    Paciente con LMA recién diagnosticada, leucocitos 180.000/µL, cefalea y confusión progresiva. ¿Cuál es el diagnóstico y el siguiente paso?

    **Respuesta**: Leucostasis (hiperleucocitosis sintomática con compromiso del SNC) — emergencia médica. Siguiente paso: medidas de soporte inmediatas (balance hídrico, control de ácido úrico) e inicio urgente de citorreducción (quimioterapia de inducción, con o sin hidroxiurea como puente); la leucaféresis es una opción individualizada que no debe retrasar la quimioterapia [113].

??? question "Caso 3 — Neutropenia febril, ¿ambulatorio u hospitalizado?"
    Paciente con cáncer de mama en quimioterapia, fiebre 38,4 °C, RAN 0,3 × 10⁹/L, clínicamente estable, MASCC 23, vive a 20 minutos del hospital con cuidador disponible. ¿Es candidata a manejo ambulatorio?

    **Respuesta**: Potencialmente sí. MASCC ≥ 21 indica bajo riesgo, y cumple criterios psicosociales/logísticos razonables (cercanía, cuidador) [114]. La decisión final requiere juicio clínico integrando estos elementos; debe recibir la primera dosis de antibiótico empírico antes de considerar el alta, y tener seguimiento cercano garantizado.

??? question "Caso 4 — Razón de transfusión en trauma"
    Paciente politraumatizado con hemorragia masiva activa. El equipo discute si usar razón 1:1:1 o 2:1:1 de GR:plasma:plaquetas. ¿Qué dice la evidencia?

    **Respuesta**: El ensayo PROPPR no mostró diferencia significativa en mortalidad a 24 horas ni 30 días entre 1:1:1 y 1:1:2, aunque 1:1:1 se asoció a menor muerte por exanguinación y mayor logro de hemostasia, sin más complicaciones [115]. El consenso actual es usar una razón ≤ 2:1:1 como punto de partida y transicionar a resucitación guiada por laboratorio (fibrinógeno, pruebas de coagulación) en cuanto estén disponibles [116]. Lo más importante es activar el protocolo sin demora, no la razón exacta inicial.

---

## 12 · Referencias

Las referencias [111]–[116] y [225]–[233] se encuentran en la [lista de referencias](../referencias.md) de la wiki. Las referencias [79], [90] y [92], usadas por remisión a otras páginas, también se listan allí.

| Cita | Descripción breve |
|---|---|
| [111] | Cairo & Bishop — clasificación y estrategias terapéuticas del SLT (Br J Haematol 2004) |
| [112] | Howard, Jones & Pui — revisión del síndrome de lisis tumoral (NEJM 2011) |
| [113] | Giammarco et al. — manejo de hiperleucocitosis y leucostasis (Expert Rev Hematol 2017) |
| [114] | Taplitz et al. — guía ASCO/IDSA de manejo de neutropenia febril (JCO 2018) |
| [115] | Holcomb et al. — ensayo PROPPR de razones de transfusión en trauma (JAMA 2015) |
| [116] | Cannon — revisión de shock hemorrágico (NEJM 2018) |
| [225] | Jones et al. — guía BCSH de síndrome de lisis tumoral (2015) |
| [226] | Freifeld et al. — guía IDSA de neutropenia febril (2011) |
| [227] | Rossaint et al. — guía europea de hemorragia traumática (2023) |
| [228] | CRASH-2 — ácido tranexámico en trauma (2010) |
| [229] | HALT-IT — ácido tranexámico en hemorragia digestiva (2020) |
| [230] | WOMAN — ácido tranexámico en hemorragia posparto (2017) |
| [231] | de Franchis et al. — consenso Baveno VII (2022) |
| [232] | Röllig & Ehninger — manejo de la hiperleucocitosis en LMA (2015) |
| [233] | Buka et al. — posición de la BSH sobre andexanet alfa (2026) |

---

## 13 · Pendientes

- [ ] Agregar sección específica de síndrome de activación macrofágica/linfohistiocitosis hemofagocítica (HLH) como urgencia hematológica
- [ ] Desarrollar hiperviscosidad sintomática (macroglobulinemia de Waldenström, mieloma IgA/IgG) como urgencia relacionada, con cross-referencia a aféresis
- [ ] Ampliar sección de hemorragia variceal y posparto con algoritmos propios (actualmente resumidos como contexto distinto al trauma)
- [ ] Agregar protocolo local de activación de MHP del Hospital Puerto Montt si existe documento institucional
- [ ] Verificar PMID/DOI de todas las referencias contra texto completo (actualmente verificadas por metadatos/resumen vía PubMed)
