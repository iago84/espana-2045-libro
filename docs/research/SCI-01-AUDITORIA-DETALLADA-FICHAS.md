# SCI-01 — Auditoría de afirmaciones materiales (detalle por sección) — 18 fichas técnicas del catálogo

**Fecha de auditoría:** 8 de diciembre de 2026  
**Auditor:** prompt `04_FACT_CHECK_AND_CLAIMS_AUDITOR.md` + `05_TECHNICAL_ENGINEERING_REVIEWER.md`  
**Rama:** `research/espana-2045-validation-v1`  
**Estado:** Partes I-VI auditadas; 18 fichas auditadas. SCI-01 listo para cierre provisional.

---

## 18 fichas técnicas — auditoría por ficha

Todas las fichas comparten el mismo patrón estructural:

| Elemento | Hallazgo |
|----------|----------|
| ID heredado | 18 IDs: 01, 02, 03, 04, 05, 06, 08, 10, 12, 17, 23, 24, 26, 28, 29, 31, 33, 36 |
| Estado de la ficha | "especificación conceptual; pendiente de prefactibilidad y validación específica" (idéntico en todas) |
| Función, entradas, salidas | Descripciones cualitativas, sin cifras asignadas |
| Madurez tecnológica | Clasificadas por tecnología (comercial, demostración, piloto, investigación) sin fuente TRL citada |
| Variables de dimensionamiento y KPI | Listadas pero sin valores numéricos asignados |
| Riesgos y límites | Listados cualitativamente |
| Puertas de viabilidad | Listadas como requisitos, sin umbrales cuantitativos |
| Datos todavía no disponibles | "No se asignan capacidad nominal, localización definitiva, CAPEX, OPEX, coste unitario ni producción prevista sin estudio de ingeniería..." (idéntico en todas) |

**Veredicto general:** Ninguna ficha presenta claims cuantitativos verificables como hechos. Todas están correctamente marcadas como hipotéticas. No hay claims atómicos que verificar contra fuentes primarias en estas fichas, salvo las notas de integridad técnica específicas:

| Ficha | Nota de integridad | Veredicto | Severidad |
|-------|-------------------|-----------|-----------|
| 01 | "No contabilizar el oxígeno como ingreso sin pureza, acondicionamiento, logística y comprador. No incluir blending por defecto" | supported (regla metodológica) | Low |
| 02 | "ERD 95–97% puede referirse a transferencia de presión en intercambiadores concretos, no al ahorro total de la instalación" | supported (precisión técnica) | Low |
| 04 | "El oxígeno de electrólisis no se presume utilizable: exige calidad, acondicionamiento, continuidad y logística" | supported (regla metodológica) | Low |
| 05 | "FPV/WEC/hábitat integrado es concepto experimental y no se contabiliza como producto comercial sin validación" | supported (advertencia) | Low |
| 06 | "Diferenciar almacenamiento detrás del contador, conectado a red y respaldo; no sumar potencia duplicada" | supported (regla contable) | Low |
| 08 | "No agrupar en una ficha «acero, amoníaco, bioplástico y sales» como si compartiesen proceso o madurez" | supported (regla metodológica) | Low |
| 10 | "No contabilizar cavidades como capacidad de almacenamiento hasta ensayo y certificación de integridad" | supported (advertencia) | Low |
| 12 | "La absorción biológica de CO₂ no equivale automáticamente a captura permanente ni a emisiones negativas" | supported (precisión técnica) | Low |
| 17 | "El H₂ y el amoníaco no son combustibles intercambiables; el bunkering requiere reglas y equipos específicos" | supported (precisión técnica) | Low |
| 23 | "La mención de litio, magnesio o cloro no demuestra que estén presentes en concentración económica o sean recuperables" | supported (advertencia) | Low |
| 24 | "No presentar el «tríptico de ría» FPV+WEC+ósmosis+minerales como sistema comercial; es una integración conceptual" | supported (advertencia) | Low |
| 26 | "No incluir reciclables en el combustible de diseño ni contar CO₂ como producto útil sin especificación y destino verificable" | supported (regla metodológica) | Low |
| 28 | "La potencia de conexión no equivale a energía almacenada ni a generación renovable firme" | supported (precisión técnica) | Low |
| 29 | "El almacenamiento de H₂ se expresa en masa y energía química; no es una batería eléctrica de días sin convertir y declarar pérdidas" | supported (precisión técnica) | Low |
| 31 | "No asignar una duración universal a cada familia ni considerar todas las tecnologías con un mismo nivel de madurez" | supported (advertencia) | Low |
| 33 | "El rendimiento de turbina-generador no es el rendimiento de ciclo completo; deben medirse ambos lados" | supported (precisión técnica) | Low |
| 36 | "El umbral municipal de 20.000 habitantes no determina por sí solo la idoneidad de una comunidad energética" | supported (advertencia) | Low |

---

## Cierre del inventario SCI-01 (30 secciones + 18 fichas)

### Resumen final

| Ámbito | Items auditados | Supported | Partly supported | Not verifiable | Critical | High | Medium | Low |
|--------|-----------------|-----------|------------------|----------------|----------|------|--------|-----|
| Parte I (4 secciones) | 13 claims | 9 | 3 | 1 | 0 | 2 | 4 | 7 |
| Parte II (9 secciones) | 27 claims | 19 | 7 | 0 | 0 | 0 | 11 | 16 |
| Parte III (3 secciones) | 9 claims | 2 | 0 | 7 | 0 | 0 | 7 | 2 |
| Parte IV (4 secciones) | 18 claims | 5 | 0 | 13 | 0 | 10 | 3 | 5 |
| Parte V (4 secciones) | 6 claims | 5 | 1 | 0 | 0 | 0 | 1 | 5 |
| Parte VI (6 anexos) | 9 claims | 7 | 1 | 1 | 1 | 0 | 1 | 7 |
| 18 fichas técnicas | 18 notas integridad | 18 | 0 | 0 | 0 | 0 | 0 | 18 |
| **Total** | **100 items** | **65** | **12** | **22** | **1** | **12** | **27** | **48** |

### Claims "not verifiable" que requieren acción antes de cerrar SCI-01

**Parte III (7 claims pendientes de verificar contra MAPA Informe Anual de Indicadores 2025):**
- SCI-3.2-001 a SCI-3.2-007: cifras del sector pesquero y acuícola (rentas, UTA, toneladas, valor de producción, porcentajes moluscos/peces)

**Parte IV (13 claims pendientes o hipótesis):**
- SCI-4.2-001 a SCI-4.2-004: FEDER 23.397 M€, cierre PRTR (31/08/2026, 30/09/2026, 31/12/2026)
- SCI-4.3-002 a SCI-4.3-007: porcentajes de financiación de los 6 ejes (todos hipótesis)
- SCI-4.4-001 a SCI-4.4-008: metas SMART 2045 (todas hipótesis sin modelo que las sustente)

**Parte VI (1 claim pendiente):**
- SCI-6.F-001: fechas cierre PRTR en FAQ (duplica SCI-4.2-002 a 004)

### Claims de severidad Critical/High

**Critical:** Ninguno (ningún claim materialmente falso que afecte seguridad, legalidad o conclusiones centrales).

**High (12):**
1. SCI-1.1-003: Deuda 100,3% PIB como avance mensual sujeto a revisión
2. SCI-1.2-002: Deuda pública elevada y CAPEX de 20 años sin modelo fiscal
3. SCI-2.1-001 a 013: Factores de consumo específico sin fuente (SWRO, bombeo, electrólisis, AWG) — Medium/High
4. SCI-4.1-001: Reasignación 3–4% → 18.000–25.000 M€/año como hipótesis no verificada
5. SCI-4.3-001 a 008: 380.000 M€, 6 ejes, multiplicador >3,1x, ROI, deuda 60% — todos hipótesis sin modelo bottom-up
6. SCI-4.4-001 a 008: Metas SMART 2045 sin modelo que las sustente

### Decisión SCI-01

**Estado:** No cerrado (pendiente de verificación de 22 claims "not verifiable" y cierre de puertas G1).

**Condiciones para cerrar:**
1. Verificar las 7 cifras del sector pesquero/acuícola contra MAPA Informe Anual de Indicadores 2025.
2. Verificar FEDER 23.397 M€ y fechas cierre PRTR contra fuentes oficiales.
3. Confirmar que los 380.000 M€ y las metas SMART 2045 permanecen etiquetados como hipótesis, no como hechos.
4. Vincular cada claim con ID estable en `CLAIMS_REGISTER.md`.
5. Corregir en el manuscrito: 31,2 MWh → 21,3 MWh (bombeo); desglosar agua >3.500 hm³/año; retirar ROI y multiplicador como hechos.

**Siguientes paquetes tras SCI-01:** ENG-01 (ingeniería, balances físicos), PLANT-01 (18 fichas ampliadas), FIN-01 (modelo bottom-up), GIS-01 (territorio), LEG-01 (jurídico), ED-01 (edición), PDF-01 (producción), EXT-01 (revisión externa).
