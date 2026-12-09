# G3-01 — Protocolo de modelo financiero bottom-up — puerta G3 Economía

**Fecha:** 8 de diciembre de 2026  
**Rama:** `research/espana-2045-validation-v1`  
**Estado:** marco de trabajo; no sustituye modelo financiero validado ni certificación de inversión.  
**Prompt aplicado:** `06_ECONOMIC_AND_FINANCIAL_REVIEWER.md`, `04_FACT_CHECK_AND_CLAIMS_AUDITOR.md`

---

## 1. Objetivo y alcance

Construir un modelo financiero bottom-up para la envoltura de 380.000 M€ (2026–2045) en 6 ejes estratégicos, con cartera de proyectos, CAPEX/OPEX anual, flujos de caja, VAN/TIR, coste medio ponderado de capital y escenarios de sensibilidad. Verificar que no hay doble contabilización ni confusión entre deuda, ahorro y retorno.

**Los 6 ejes del manuscrito:**
1. Agua–sol–hidrógeno–bombeo: 140.000 M€ (36,84%)
2. Soberanía agroalimentaria y rural: 75.000 M€ (19,74%)
3. Logística intermodal y puertos: 65.000 M€ (17,11%)
4. I+D+i, IA y reindustrialización: 60.000 M€ (15,79%)
5. Modernización del Estado y gobernanza: 20.000 M€ (5,26%)
6. Reserva de contingencia: 20.000 M€ (5,26%)

---

## 2. Reglas de contabilidad (prompt 06)

| Regla | Descripción |
|-------|-------------|
| Separar CAPEX de OPEX | CAPEX = gasto de inversión (activos); OPEX = gasto de operación anual (personal, energía, agua, seguros, mantenimiento). |
| No sumar ahorros, ingresos, externalidades y retornos que se solapan | Cada flujo debe tener perímetro definido; evitar doble contabilización. |
| Separar deuda, ahorro y retorno | La deuda es un pasivo; el ahorro es un flujo neto; el retorno es rentabilidad sobre capital invertido. |
| Año de precios declarado | Todas las cifras en euros constantes 2026 (o año base declarado explícitamente). |
| Tratar rangos de coste de etapa temprana como screening allowances | No como cotizaciones EPC definitivas. |
| No describir una envoltura de financiación como presupuesto disponible | Los porcentajes de financiación son hipótesis hasta tener compromisos verificables. |
| No llamar bankable a un proyecto sin diligencia | Requiere contratos, permisos e independiente review. |
| Rotular ROI y multiplicador >3,1x como hipótesis | No presentar como resultados demostrados. |

---

## 3. Estructura del modelo bottom-up

### 3.1 Cartera de proyectos por eje y año

Para cada eje i (1..6) y cada año t (2026..2045):

```
CAPEX_i,t = suma de proyectos_j,t × coste_unitario_j × (1 + contingencia_j)
OPEX_i,t = suma de proyectos_j,t × coste_unitario_O&M_j
Ingresos_i,t = suma de proyectos_j,t × precio_venta_j × volumen_j,t
```

**Restricciones:**
- Cada proyecto debe tener ID único, tecnología, ubicación (pendiente GIS-01), año de inicio y final, CAPEX, OPEX, vida útil.
- No doble contabilización: un proyecto no puede aparecer en dos ejes.
- Los porcentajes de financiación de los 6 ejes (55/25/20, etc.) son hipótesis; requieren compromisos verificables por fuente.

### 3.2 Flujo de caja anual

```
FCF_t = Ingresos_t − OPEX_t − CAPEX_t − ΔCapital de trabajo − Impuestos
```

Donde:
- Ingresos_t = ventas de productos/servicios (agua, H₂, electricidad, alimentos, logística, etc.)
- CAPEX_t = desembolso de inversión del año
- ΔCapital de trabajo = variación de existencias, cobros y pagos pendientes
- Impuestos = Impuesto de Sociedades sobre beneficio antes de impuestos

### 3.3 Métricas de rentabilidad

| Métrica | Fórmula | Uso |
|---------|---------|-----|
| VAN | Σ FCF_t / (1 + WACC)^t | Valor presente neto del proyecto |
| TIR | Solución de Σ FCF_t / (1 + TIR)^t = 0 | Rentabilidad interna del proyecto |
| Payback | Año en que Σ FCF acumulado ≥ 0 | Tiempo de recuperación de la inversión |
| WACC | (E/V × Re) + (D/V × Rd × (1 − Tc)) | Coste medio ponderado de capital |
| ROI | Beneficio neto / Inversión inicial | Rentabilidad sobre capital invertido (hipótesis) |

---

## 4. Supuestos que deben declararse explícitamente

| Supuesto | Valor por defecto | Justificación requerida |
|----------|-------------------|------------------------|
| Año de precios | Euros constantes 2026 | Declarar en todas las cifras |
| Deflactores sectoriales | Pendiente | Tabla de inflación por sector (energía, construcción, maquinaria) |
| Coste de capital / WACC | Pendiente | Estructura deuda/capital, tipos de interés, prima de riesgo país |
| Factor de utilización | Pendiente | Por tecnología y año (curva de aprendizaje) |
| Rampa de ejecución (ramp-up) | Pendiente | Curva anual de desembolso 2026–2045 |
| Precio eléctrico | Pendiente | Series horarias, escenarios de mercado |
| Precio del agua | Pendiente | Por uso y cuenca |
| Vida útil por activo | Pendiente | Por tecnología (electrólisis, SWRO, bombeo, baterías) |
| Coste de reposición | Pendiente | Reposición de activos al final de vida útil |

---

## 5. Escenarios y sensibilidad

### 5.1 Escenarios

| Escenario | Supuestos clave | Probabilidad |
|-----------|-----------------|--------------|
| Prudente | CAPEX +20%, OPEX +15%, precios de venta −10%, factor de utilización −15% | 25% |
| Central | CAPEX base, OPEX base, precios de venta base, factor de utilización base | 50% |
| Favorable | CAPEX −15%, OPEX −10%, precios de venta +10%, factor de utilización +10% | 25% |

### 5.2 Variables de sensibilidad

Al menos las siguientes:
- CAPEX (±20%)
- OPEX (±15%)
- Coste de capital / WACC (±2 pp)
- Inflación / deflactores (±2 pp)
- Precio eléctrico (±30%)
- Precio del agua (±30%)
- Disponibilidad y factor de utilización (±20%)
- Retrasos en la entrada en operación (±2 años)

### 5.3 Análisis de sensibilidad

Para cada variable: tornado o tabla de impacto en VAN y TIR. Identificar las 3 variables con mayor impacto.

---

## 6. Análisis fiscal y sostenibilidad de deuda

| Concepto | Tratamiento | Estado |
|----------|-------------|--------|
| Deuda pública ≤60% PIB en 2045 | Aspiración condicionada (no previsión) | Requiere senda de crecimiento, inflación, saldo primario, tipos de interés |
| Pasivos contingentes | Garantías, contratos de compra, concesiones | No cuantificados; consolidar en análisis fiscal |
| Aportaciones de capital | Compromisos plurianuales del sector público | Deben consolidarse y someterse a análisis de sostenibilidad |
| Impacto en déficit | Gasto de inversión vs ahorro/retorno | No confundir reducción de gasto bruto con ahorro fiscal neto |

---

## 7. Tratamiento de ROI y multiplicador

| Concepto | Tratamiento en el manuscrito | Tratamiento en G3 |
|----------|------------------------------|-------------------|
| Múltiplo agregado >3,1x | Hipótesis original, no resultado demostrado | Rotular como hipótesis de diseño, no como resultado |
| ROI sectoriales 2,5x–5,0x | Hipótesis originales | Definir ROI (financiero, fiscal, socioeconómico), flujos, descuento, horizonte |
| Retornos sectoriales | No demostrados | No presentar como hechos; requerir modelo bottom-up |

---

## 8. Decisión G3

**Puerta G3: Pendiente de apertura.**

Condiciones para aprobar G3:
1. Cartera de proyectos desglosada por eje, año y tecnología (sin doble contabilización).
2. CAPEX/OPEX anual con año de precios declarado (euros constantes 2026).
3. Calendario anual de desembolso y senda de inflación.
4. Estructura de financiación por fuente con compromisos verificables.
5. Flujos de caja anuales, VAN, TIR, payback, WACC.
6. Análisis de sensibilidad con al menos 5 variables clave.
7. Escenarios prudente/central/favorable con supuestos explícitos.
8. Análisis fiscal: sostenibilidad de deuda, pasivos contingentes, impacto en déficit.
9. ROI y multiplicador >3,1x rotulados como hipótesis.
10. Revisión independiente del modelo financiero.

Hasta entonces: no publicar VAN, TIR, retorno, multiplicador ni impacto fiscal. Los 380.000 M€ describen un escenario de inversión propuesto, no un presupuesto aprobado.

**Siguiente puerta tras G3:** GIS-01 (Territorio) — emplazamientos validados, mapas de restricciones, matriz de competencias.

---

## 9. Archivos asociados

- `docs/research/task-briefs/G3-task-brief.md` — task brief de esta puerta
- `docs/research/FIN-01-AUDITORIA-ECONOMICA.md` — auditoría económica inicial (envoltura 380.000 M€)
- `docs/research/FIN_01_FINANCIAL_MODEL_RECONCILIATION.md` — reconciliación aritmética
- `docs/research/G2-01-PROTOCOLO-HORARIO-8760.md` — balances físicos (entradas para el modelo financiero)
