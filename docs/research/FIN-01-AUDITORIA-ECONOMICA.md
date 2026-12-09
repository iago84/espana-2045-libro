# FIN-01 — Auditoría económica y financiera (prompt 06: Economic & Financial Reviewer)

**Fecha de auditoría:** 8 de diciembre de 2026  
**Auditor:** prompt `06_ECONOMIC_AND_FINANCIAL_REVIEWER.md`  
**Rama:** `research/espana-2045-validation-v1`  
**Estado:** reconciliación aritmética de la envolvente; modelo de inversión no validado.

---

## 1. Sistema bajo revisión

ESPAÑA 2045 — envoltura de inversión de 380.000 M€ (2026–2045) en 6 ejes estratégicos, con porcentajes de financiación hipotéticos, metas SMART 2030/2035/2045 y objetivo de deuda ≤60% PIB en 2045.

---

## 2. Separación de conceptos de financiación (prompt 06)

| Concepto | Tratamiento en el manuscrito | Estado | Observación |
|----------|------------------------------|--------|-------------|
| CAPEX por eje | 140.000 / 75.000 / 65.000 / 60.000 / 20.000 / 20.000 M€ | Hipótesis | Suma aritmética correcta; no es cartera bottom-up |
| OPEX | No declarado | Ausente | Requerido para flujos de caja |
| Coste de capital | No declarado | Ausente | Tasa de descuento, estructura de deuda |
| Financiación privada | 55% / 45% / 40% / 40% / 60% / 0% por eje | Hipótesis | No comprometida; depende de rentabilidad y riesgo |
| Fondos UE | 25% / 0% / 40% / 25% / 0% / 40% por eje | Hipótesis | No asignación a convocatorias concretas |
| Presupuesto público | 20% / 30% / 35% / 35% / 40% / 0% por eje | Hipótesis | Sin senda presupuestaria ni análisis de sostenibilidad |
| Reserva de contingencia | 20.000 M€ (5,26%) | No financiada | Sin vehículo, liquidez ni gobernanza |

**Regla aplicada:** Tratar rangos de coste de etapa temprana como screening allowances, no como cotizaciones EPC. Ningún porcentaje de financiación es un acuerdo con la Comisión, BEI, comunidades autónomas o inversores.

---

## 3. Verificación aritmética

| Cálculo | Resultado | Estado |
|---------|-----------|--------|
| 140.000 + 75.000 + 65.000 + 60.000 + 20.000 + 20.000 | 380.000 M€ | Correcto |
| 380.000 / 20 años | 19.000 M€/año (media aritmética) | Correcto, pero no es calendario |
| 19.000 / 1.690.012 (PIB 2025 INE avance) | 1,124% del PIB 2025 | Comparación de escala, no ratio anual constante |
| 5 primeros ejes: fuentes porcentuales | 360.000 M€ | No comprometidas ni verificadas |
| Reserva: 20.000 M€ | Sin capitalización | No debe denominarse fondo |

**Hallazgo:** La aritmética es correcta, pero la media anual no constituye un calendario financiero. Las inversiones dependen de permisos, licitaciones, capacidad industrial, acceso a red y maduración de la demanda.

---

## 4. Riesgos de doble contabilización y costes omitidos

| Riesgo | Dónde aparece | Severidad | Mitigación requerida |
|--------|---------------|-----------|----------------------|
| Sumar ahorros, ingresos, externalidades y retornos que se solapan | Múltiples ejes | High | Contrafactual, perímetro consistente, evitar suma de impactos brutos |
| Confundir deuda, ahorro y retorno | Cuadro SMART 4.4 | High | Definir retorno financiero vs fiscal vs socioeconómico |
| Multiplicador agregado >3,1x sin demostración | Sección 4.3 | High | Método de agregación, doble contabilización, evidencia causal |
| ROI sectoriales 2,5x–5,0x sin definición | Sección 4.3 | High | Definir ROI, flujos, descuento, horizonte, externalidades |
| CAPEX sin OPEX, reposición, seguros, financiación | Todas las fichas | High | Incluir coste de ciclo de vida completo |
| Confundir GW de potencia con MWh de energía | Cuadro SMART (almacenamiento) | Medium | Separar potencia, energía almacenada y energía entregable |

---

## 5. Escenarios y sensibilidad — pendientes

| Elemento | Estado | Qué falta |
|----------|--------|-----------|
| Escenario prudente / central / favorable | Declarado en 4.4 | Parámetros cuantitativos, supuestos, probabilidades |
| Sensibilidad CAPEX, OPEX, coste de capital, inflación | Listada en 4.4 | Rangos, tornados, impacto en VAN/TIR |
| VAN y TIR por proyecto | Ausente | Cartera de proyectos, flujos de caja, tasa de descuento |
| Payback y coste medio ponderado de capital | Ausente | Estructura de deuda, garantías, fiscalidad |
| Análisis coste-beneficio socioeconómico | Ausente | Contrafactual, externalidades, efectos distributivos |

---

## 6. Restricción fiscal y pasivos contingentes

| Concepto | Tratamiento | Estado |
|----------|-------------|--------|
| Deuda pública ≤60% PIB en 2045 | Aspiración condicionada (4.3, 4.4) | No es consecuencia automática; requiere senda de crecimiento, inflación, saldo primario |
| Garantías, contratos de compra, concesiones | Reconocidos como riesgo (4.3, 5.2) | Deben consolidarse y someterse a análisis fiscal |
| Aportaciones de capital y obligaciones de servicio | Reconocidas como compromiso plurianual | Pasivos contingentes no cuantificados |

**Regla aplicada:** No describir una envelopa de financiación como presupuesto disponible. No llamar bankable a un proyecto sin diligencia, contratos, permisos e independiente review.

---

## 7. Supuestos que deben declararse explícitamente

| Supuesto | Estado en manuscrito | Requerido |
|----------|---------------------|-----------|
| Año de precios (base 2026 propuesta) | Mencionado | Declarar explícitamente en todas las cifras |
| Deflactores sectoriales | Ausente | Tabla de inflación por sector |
| Coste de capital | Ausente | Tasa de descuento, estructura deuda/capital |
| Factor de utilización y disponibilidad | Ausente | Por tecnología y año |
| Rampa de ejecución (ramp-up) | Ausente | Curva anual de desembolso 2026–2045 |
| Precio eléctrico y del agua | Ausente | Series horarias, escenarios de mercado |
| Coste de reposición y vida útil | Ausente | Por activo y tecnología |

---

## 8. Decisión FIN-01

**No cerrado.** La envoltura de 380.000 M€ es aritméticamente consistente, pero económicamente no validada.

**Condiciones para aprobar (puerta G3 — Economía):**
1. Cartera de proyectos desglosada por eje, año y tecnología (sin doble contabilización).
2. CAPEX/OPEX anual con año de precios declarado (euros constantes 2026).
3. Calendario anual de desembolso y senda de inflación.
4. Estructura de financiación por fuente con compromisos verificables (no porcentajes hipotéticos).
5. Flujos de caja anuales, VAN, TIR, payback, coste medio ponderado de capital.
6. Análisis de sensibilidad (CAPEX, OPEX, coste de capital, inflación, precios eléctrico/agua, disponibilidad, utilización, retrasos).
7. Contrafactual y prevención de doble contabilización.
8. Análisis fiscal: sostenibilidad de deuda, pasivos contingentes, impacto en déficit.
9. Escenarios prudente/central/favorable con probabilidades.
10. Revisión independiente del modelo financiero.

Hasta entonces: no publicar VAN, TIR, retorno, multiplicador ni impacto fiscal. Los 380.000 M€ describen un escenario de inversión propuesto, no un presupuesto aprobado.
