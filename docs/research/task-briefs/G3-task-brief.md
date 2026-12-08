# ESPAÑA 2045 — TASK BRIEF: G3 Economía y modelo bottom-up FIN-01

## Objective
Completar la puerta G3 (Economía) del plan de validación: construir un modelo financiero bottom-up para la envoltura de 380.000 M€ (2026–2045) con cartera de proyectos, CAPEX/OPEX anual, flujos de caja, VAN/TIR, coste medio ponderado de capital y escenarios de sensibilidad. Verificar que no hay doble contabilización ni confusión entre deuda, ahorro y retorno.

## Context
- Rama de trabajo: `research/espana-2045-validation-v1` (no `main`).
- Documentos de referencia: `docs/research/FIN-01-AUDITORIA-ECONOMICA.md`, `docs/research/FIN_01_FINANCIAL_MODEL_RECONCILIATION.md`, `docs/research/SCI-01-CIERRE-PROVISIONAL.md`, `docs/research/G2-01-PROTOCOLO-HORARIO-8760.md`, `docs/research/ENG-01-AUDITORIA-INGENIERIA.md`.
- Estado: SCI-01 cerrado (puerta G1 superada). FIN-01 parcial: la envoltura de 380.000 M€ es aritméticamente correcta pero no validada económicamente. OPEX, coste de capital, flujos de caja, VAN/TIR, sensibilidad ausentes.
- Las metas SMART 2045 (SCI-4.4) son hipótesis sin modelo que las sustente.
- Dependencia previa: G2 (ingeniería) debe estar avanzado para que el modelo financiero tenga entradas físicas creíbles, pero G3 puede definirse en paralelo con placeholder hasta que G2 entregue datos.

## Scope
- Definir protocolo de modelo bottom-up: cartera de proyectos por eje y año, sin doble contabilización.
- CAPEX anual por paquete de trabajo, año de precios (euros constantes 2026), deflactores sectoriales.
- OPEX anual: personal, energía, agua, seguros, mantenimiento, reposición de activos.
- Estructura de financiación por fuente con compromisos verificables (no porcentajes hipotéticos).
- Flujos de caja anuales, VAN, TIR, payback, coste medio ponderado de capital.
- Escenarios prudente / central / favorable y sensibilidades (CAPEX, OPEX, coste de capital, inflación, precios eléctrico/agua, disponibilidad, utilización, retrasos).
- Contrafactual y prevención de doble contabilización (no sumar ahorros, ingresos, externalidades y retornos que se solapan).
- Análisis fiscal: sostenibilidad de deuda, pasivos contingentes, impacto en déficit.
- Tratamiento de ROI y multiplicador >3,1x: rotular como hipótesis, no como resultados.

## Non-goals
- No publicar VAN, TIR, retorno, multiplicador ni impacto fiscal hasta disponer del modelo validado.
- No certificar viabilidad económica ni inversión.
- No asignar emplazamientos definitivos (pendiente GIS-01).
- No fusionar a `main` ni publicar sin aprobación explícita.

## Required specialist prompts
- `docs/prompts/00_MASTER_SYSTEM.md` (entrada obligatoria).
- `docs/prompts/06_ECONOMIC_AND_FINANCIAL_REVIEWER.md` (método, separar conceptos, evitar doble contaje).
- `docs/prompts/04_FACT_CHECK_AND_CLAIMS_AUDITOR.md` (verificación de claims cuantitativos).
- `docs/prompts/13_TASK_BRIEF_TEMPLATE.md` (esta ficha).

## Evidence requirements
- Año de precios declarado explícitamente (euros constantes 2026).
- Fuente de cada suposto de coste: licitaciones, cotizaciones, estudios de referencia, precios de mercado.
- Tasa de descuento con justificación (coste medio ponderado de capital o tipo social de descuento).
- Cada flujo de caja debe llevar: año, concepto, importe, fuente, incertidumbre.
- No fabricar citas, páginas, enlaces ni metadatos de fuentes.

## Files and outputs
| Path | Formato | Descripción |
|------|---------|-------------|
| `docs/research/G3-01-PROTOCOLO-MODELO-BOTTOM-UP.md` | Markdown | Protocolo de modelización financiera, supuestos, reglas de contabilidad |
| `docs/research/G3-02-CARTERA-PROYECTOS-POR-EJE.md` | Markdown | Cartera de proyectos desglosada por eje, año y tecnología |
| `docs/research/G3-03-FLUJOS-CAJA-VAN-TIR.md` | Markdown | Flujos de caja anuales, VAN, TIR, payback, WACC |
| `docs/research/G3-04-SENSIBILIDAD-ESCENARIOS.md` | Markdown | Escenarios prudente/central/favorable, análisis de sensibilidad |
| `scripts/g3_modelo_financiero.py` (opcional) | Python | Esqueleto de modelo financiero si se decide automatizar |

## Acceptance criteria
- 6 ejes desglosados en cartera de proyectos por año y tecnología (sin doble contabilización).
- CAPEX/OPEX anual con año de precios declarado (euros constantes 2026).
- Calendario anual de desembolso 2026–2045 y senda de inflación.
- Estructura de financiación por fuente con compromisos verificables (no porcentajes hipotéticos).
- Flujos de caja anuales, VAN, TIR, payback, coste medio ponderado de capital.
- Análisis de sensibilidad con al menos 5 variables clave.
- Escenarios prudente/central/favorable con probabilidades o supuestos explícitos.
- Análisis fiscal: sostenibilidad de deuda (≤60% PIB en 2045 como aspiración condicionada, no previsión), pasivos contingentes.
- ROI y multiplicador >3,1x rotulados como hipótesis, no como resultados demostrados.
- Resultados revisables en PR sin modificaciones no relacionadas.

## Risks and open questions
- No hay cartera de proyectos identificada (pendiente de ingeniería G2 y territorio GIS-01).
- No hay cotizaciones CAPEX/OPEX cerradas (falta alcance EPC, geografía, conexión).
- El 380.000 M€ es una envoltura de screening, no un presupuesto aprobado.
- No hay validación independiente de finanzas (pendiente revisión externa EXT-01).
- Los porcentajes de financiación de los 6 ejes son hipótesis; requieren compromisos verificables.

## Repository constraints
- Rama: `research/espana-2045-validation-v1`; no commitear directamente a `main`.
- Abrir PR draft con resumen y riesgos; no fusionar sin autorización explícita.
- Preservar cambios no relacionados; diffs pequeños y reviewables.

## Final report
- Resumen de hallazgos y decisiones.
- Archivos cambiados y rutas.
- Fuentes utilizadas con URL y fecha de acceso.
- Cálculos realizados y resultados.
- Comandos y tests ejecutados con resultados exactos.
- Limitaciones y bloqueadores documentados.
- Enlace al PR draft.
