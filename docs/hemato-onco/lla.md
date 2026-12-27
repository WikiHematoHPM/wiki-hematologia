# Leucemia linfoblástica aguda de células B (LLA-B) en mayores de 60 años y pacientes frágiles

!!! info "Ficha de la página"
    **Última revisión:** 2026-12-26 · **Fuente base:** recomendaciones ELN 2024 [204] y ensayos clínicos publicados. ELN revisada por extractos y ensayos por resumen (**[V-RS]**), salvo E1910 [207] (texto completo, **[V-TF]**). Las dosis deben confirmarse en el protocolo del estudio o la ficha técnica antes de prescribir.

## Apunte visual

![Apunte visual: LLA-B Ph positiva y negativa](../img/apuntes/lla-1-primera-linea.png){ width="660" }

[Descargar en PNG](../img/apuntes/lla-1-primera-linea.png){ download }

![Apunte visual: LLA-B, soporte y recaída](../img/apuntes/lla-2-seguridad-recaida.png){ width="660" }

[Descargar en PNG](../img/apuntes/lla-2-seguridad-recaida.png){ download }

## 1. Resumen rápido

- En los mayores predomina la estirpe B y la LLA **Ph+** es frecuente (24–51 %) [204] **[V-RS]**.
- La muerte precoz depende de la edad y la comorbilidad; una **prefase** ayuda a estabilizar antes de inducir [204] **[V-RS]**.
- **Ph+:** el inhibidor de tirosina quinasa (ITK) es el componente central y permite reducir la quimioterapia [204] **[V-RS]**.
- **Ph−:** los anticuerpos (inotuzumab, blinatumomab, rituximab) permiten regímenes de menor intensidad [204][208][209] **[V-RS]**.
- La **enfermedad medible residual (EMR)** guía las decisiones; umbral habitual 0,01 % [204] **[V-RS]**.

### En Chile

- En Chile (2024): 1.028 leucemias en ≥15 años → 570 agudas (55 %) → **~140 LLA-B** estimadas. [39]
- La LLA-B en mayores de 60 años y frágiles está incorporada a la canasta GES desde el 1 de diciembre de 2025 (D.S. N.º 29/2025) [39].

## 2. Evaluación inicial

| Qué definir | Para qué |
|---|---|
| Comorbilidad (p. ej., HCT-CI), estado funcional y fragilidad | Elegir intensidad |
| *BCR::ABL1* (Ph) | Agregar ITK |
| CD20, CD19 y CD22 | Rituximab, blinatumomab, inotuzumab |
| Citogenética de alto riesgo | Pronóstico y trasplante |
| Serología de hepatitis B | Antes de rituximab |

No hay consenso sobre el manejo óptimo en los pacientes mayores [204] **[V-RS]**: ofrecer un ensayo clínico cuando exista.

## 3. Algoritmo

```mermaid
flowchart TD
    A["LLA-B en ≥60 años o frágil"] --> P["Prefase y evaluación"]
    P --> Q{"¿BCR::ABL1?"}
    Q -- "Ph+" --> T["ITK + corticoides o quimioterapia reducida"]
    T --> B["Blinatumomab"]
    Q -- "Ph−" --> I["Inotuzumab + quimioterapia de baja intensidad"]
    I --> M["Consolidación (blinatumomab) y mantención"]
    B --> E{"EMR"}
    M --> E
    E -- "Persiste o reaparece" --> R["Cambiar de terapia; valorar alo-TPH si es candidato"]
```

## 4. LLA-B Ph positiva

| Estrategia | Evidencia | Resultado |
|---|---|---|
| **Dasatinib + glucocorticoides → blinatumomab** (D-ALBA, fase 2, 24–82 años, mediana 54) [205] | Sin quimioterapia | RC 98 %; respuesta molecular 60 % tras 2 ciclos de blinatumomab; SG 95 % y SLE 88 % a 18 meses **[V-RS]** |
| **Ponatinib vs imatinib** + quimioterapia reducida (PhALLCON, fase 3, ≥18 años, mediana 54) [206] | Aleatorizado | RC con EMR negativa al final del ciclo 3: 34,4 % vs 16,7 %; eventos arteriales 2,5 % vs 1,2 % **[V-RS]** |

- **Ponatinib:** 30 mg/día, bajar a 15 mg al lograr RC con EMR negativa [206] **[V-RS]**.
- Con regímenes sin quimioterapia hay recaídas en SNC: la profilaxis debe ser intensiva [204] **[V-RS]**.
- El papel del alo-TPH puede reducirse con los ITK de tercera generación; requiere estudios prospectivos [204] **[V-RS]**.
- Ambos ensayos incluyeron adultos de todas las edades: no son específicos de mayores ni de frágiles.

## 5. LLA-B Ph negativa

### 5.1 Inotuzumab + quimioterapia de baja intensidad

| Estudio | Población | Esquema | Resultado |
|---|---|---|---|
| **EWALL-INO** (fase 2) [208] | ≥55 años (mediana 68), CD22+ | Prefase; inducción 1: vincristina, dexametasona e inotuzumab 0,8 mg/m² d1 y 0,5 mg/m² d8 y d15; inducción 2: ciclofosfamida, dexametasona e inotuzumab 0,5 mg/m² d1 y d8; consolidación y mantención de 18 meses | RC/RCp 90 %; SG a 1 año 73,2 %; 1 caso de obstrucción sinusoidal **[V-RS]** |
| **Mini-hyper-CVD + inotuzumab ± blinatumomab** (fase 2) [209] | ≥60 años (mediana 68) | Quimioterapia atenuada; inotuzumab fraccionado y 4 ciclos de blinatumomab (tras enmienda) | SLP a 5 años 44 %; obstrucción sinusoidal 8 %; muertes por infección 10 % y por neoplasia mieloide secundaria 11 % **[V-RS]** |

### 5.2 Blinatumomab en consolidación

- **E1910** (fase 3, 30–70 años, Ph−, EMR negativa tras inducción e intensificación) [207] **[V-TF]**: SG a 3 años 85 % vs 68 % (HR 0,41) al agregar blinatumomab a la quimioterapia de consolidación.
- En **≥55 años** el beneficio fue menor y el intervalo de confianza incluye el 1: SG 70 % vs 65 % (HR 0,66; IC 95 % 0,33–1,35) [207] **[V-TF]**.
- Dosis: 28 µg/día durante 4 semanas por ciclo [207] **[V-TF]**.
- Más eventos neuropsiquiátricos grado ≥3 (23 % vs 5 %) [207] **[V-TF]**.

### 5.3 Rituximab (CD20+)

- ELN recomienda agregarlo, con al menos 8 dosis [204] **[V-RS]**.
- El ensayo aleatorizado que lo demostró incluyó solo pacientes de **18–59 años** [212] **[V-RS]**.

!!! warning "Toxicidad en mayores"
    En la primera experiencia con inotuzumab, quimioterapia en dosis reducidas y rituximab en mayores de 63 años, la mortalidad en remisión fue 22–25 %: usar con cautela [204] **[V-RS]**.

## 6. Profilaxis del SNC y soporte

- Profilaxis del SNC en **todos**: quimioterapia intratecal (8–15 dosis en total) y fármacos sistémicos que penetren al SNC [204] **[V-RS]**.
- La asparaginasa, si se usa, suele iniciarse más tarde, en la consolidación [204] **[V-RS]**.
- Profilaxis antiinfecciosa, de lisis tumoral y soporte transfusional según protocolo institucional.

## 7. Recaída o refractariedad

| Fármaco | Ensayo (frente a quimioterapia) | Resultado |
|---|---|---|
| **Blinatumomab** | TOWER [210] | SG mediana 7,7 vs 4,0 meses **[V-RS]** |
| **Inotuzumab** | INO-VATE [211] | RC/RCi 80,7 % vs 29,4 %; obstrucción sinusoidal 11 % vs 1 % **[V-RS]** |

- **Inotuzumab antes de alo-TPH:** no más de 2 ciclos, evitar doble alquilante en el acondicionamiento y vigilar el hígado [204] **[V-RS]**.
- La recaída es una urgencia: derivar a un centro con experiencia [204] **[V-RS]**.

## 8. Puntos clave para residentes e internos

1. En un adulto mayor con LLA-B, pedir siempre *BCR::ABL1*, CD20 y CD22.
2. Ph+: el ITK es la base; puede evitarse gran parte de la quimioterapia.
3. Ph−: inmunoterapia con quimioterapia de baja intensidad.
4. Profilaxis del SNC siempre.
5. Con inotuzumab, vigilar la obstrucción sinusoidal hepática.
6. La EMR decide el siguiente paso.

## 9. Referencias de esta página

[39], [204] a [212]: ver la [lista completa](../referencias.md).

## 10. Pendientes

- [ ] Leer completas las recomendaciones ELN 2024 y las publicaciones de los ensayos **[PV]**.
- [ ] Dosis y seguridad de dasatinib según ficha técnica **[PV]**.
- [ ] Criterios de respuesta (ELN 2024, diagnóstico) **[PV]**.
- [ ] Manejo específico del paciente frágil no candidato a inmunoterapia **[PV]**.
