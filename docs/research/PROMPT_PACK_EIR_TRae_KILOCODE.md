# EIR Prompt Pack — TRAE y KiloCode

**Uso:** copiar un prompt cada vez. Todos los prompts asumen el repositorio `iago84/espana-2045-libro` y la rama `research/espana-2045-validation-v1`.

## Prompt 0 — Maestro de continuidad y disciplina

Actúa como arquitecto principal de ingeniería de sistemas, energía, agua, software industrial y análisis económico del programa EIR (Estaciones Intermodales de Recursos), integrado en ESPAÑA 2045.

Antes de tocar código:
1. Inspecciona rama, HEAD, estado git, estructura, documentación, tests y workflows.
2. Lee `docs/research/EIR_10_HISTORY_DECISIONS_AND_BACKLOG.md`, `EIR_11_DEMONSTRATOR_AND_BUSINESS_CASE.md`, `EIR_SIMULATOR_PRODUCT_SPEC.md` y EIR-00 a EIR-09.
3. No asumas que los documentos reflejan el estado exacto del código: verifica.
4. Trabaja exclusivamente en `research/espana-2045-validation-v1`. No modificar ni fusionar main. No desplegar ni publicar.

Principios:
- Separar hechos, datos medidos, fuentes oficiales, cotizaciones, hipótesis y placeholders.
- Unidades SI y unidades explícitas; declarar fronteras de sistema.
- No inventar curvas de fabricante, permisos, precios, ubicaciones, APIs ni rendimientos.
- No llamar «validado» a un test de software como validación física.
- Preservar artefactos históricos; cambios de motor con tests de regresión.
- Hacer commits pequeños, explicar decisiones, ejecutar tests y reportar resultados reales.

Primera tarea: producir un inventario del estado real y un plan de ejecución por dependencias. Luego ejecutar la siguiente tarea concreta que se solicite, sin reescribir todo el repositorio.

## Prompt 1 — Auditoría y corrección del motor horario

Audita `scripts/eir_hourly_simulator.py` y sus tests. Hay un riesgo conocido: el simulador puede contabilizar producción RO incluso cuando la potencia de cargas fijas no se ha suministrado completamente. Comprueba el flujo de potencia hora a hora y corrige el despacho para que ninguna planta produzca si no recibe la energía e insumos necesarios.

Requisitos:
- Formaliza balance de energía horario y anual.
- Separa potencia solicitada, servida, no servida y vertida.
- Define prioridades configurables de cargas críticas, RO, BESS y electrólisis.
- La producción de agua debe depender de potencia RO efectivamente alimentada; el H₂ depende de potencia electrolizador efectivamente alimentada.
- No superar capacidades de equipos ni inventarios útiles.
- Modela pérdidas de almacenamiento, eficiencia carga/descarga separadas y reserva mínima.
- Validar CSV: 8760 timestamps, orden, duplicados, huecos, timezone, NaN, rangos, unidades y disponibilidad.
- Añade trazas horarias CSV y reporte JSON reproducible.
- Añade tests de conservación de masa/energía, corte total de red, batería agotada, equipo fuera de servicio, tanque lleno/vacío, demanda superior a oferta, disponibilidad parcial y perfil límite.
- Documenta límites que aún no modela.

No uses optimización todavía. Primero consigue un motor determinista correcto, auditable y probado. No alteres resultados históricos sin documentar el cambio de versión.

## Prompt 2 — Construcción del MVP EIR Simulator

Implementa la especificación `docs/research/EIR_SIMULATOR_PRODUCT_SPEC.md` como aplicación local-first. Stack recomendado: Python 3.12, Streamlit, Pydantic, Pandas/NumPy, Plotly, SQLite y Pytest. Inspecciona dependencias existentes y adapta sin duplicar.

Entregables:
- `app.py` o entrypoint claro y paquete `eir_sim/`.
- UI multipágina: resumen, recursos, agua, energía, BESS, H₂, control, simulación, economía y comparador.
- Controles interactivos con unidades y rangos.
- Presets costera/interior/industrial editables.
- Resultados 8760h y visualización de series.
- Gráficos de flujo, potencia, inventarios, producción/demanda, CAPEX/OPEX y sensibilidad.
- Guardar/duplicar/versionar escenarios en SQLite.
- Exportar configuración JSON, series CSV e informe HTML.
- Datos sintéticos etiquetados y un CSV de ejemplo.
- Validaciones y mensajes de error comprensibles.
- README de instalación para Windows, WSL Ubuntu y Linux.
- Tests unitarios y de integración.

El motor no debe depender de Streamlit. No introducir datos de localización o precios reales no suministrados. No hacer despliegue. Al final ejecuta la suite y entrega comandos exactos, estructura, limitaciones y lista de archivos.

## Prompt 3 — EIR costera: captación, desalación y ambiente

Desarrolla la configuración costera en un escenario independiente. Compara toma abierta distribuida por ramales, pozos playeros, galerías filtrantes y solución mixta. Usa el caso 20.000 m³/d solo como referencia editable, no como tamaño decidido.

Calcula balances de captación, pretratamiento, RO, permeado, salmuera, bombeo, energía, almacenamiento y demanda. Implementa N+1 con capacidad remanente calculada; no supongas que aislar un ramal conserva el 100% de caudal. Añade pérdidas, TDH, velocidad, NPSH como dato requerido (no inventar), transitorios/golpe de ariete como análisis pendiente.

Incluye matriz de impactos: arrastre/atrapamiento, bentos, turbidez, ruido, navegación, oleaje, corrosión, biofouling, descarga de salmuera y acumulación de químicos. Lista datos de campo y permisos. No declarar apta ninguna costa sin batimetría, corrientes, sedimentos, biodiversidad y evaluación ambiental.

## Prompt 4 — EIR interior: agua recuperada y lluvia

Crea preset interior sin desalación. Modela agua regenerada, lluvia, almacenamiento, tratamiento por calidad/uso, pérdidas, restricciones estacionales, sequía y demanda. Distingue agua bruta, regenerada, industrial, potable y contra incendios. Nunca declarar potable agua regenerada sin tratamiento y cumplimiento normativo aplicable.

Implementa balance mensual y horario, curvas de aportación, reserva de sequía, prioridad de demandas y escenarios de año seco/medio/húmedo. Identifica permisos, derechos, concesiones, plan de gestión del riesgo, calidad, conexión eléctrica y suelo. No inventes un municipio o caudales locales.

## Prompt 5 — EIR industrial: electricidad, H₂ y calor

Construye preset industrial basado en demanda/oferta contractual. Modela conexión eléctrica, PPA/renovables, BESS, electrolizador modular, agua de alimentación, compresión, buffer, expedición y recuperación de calor.

Calcula consumo específico y producción efectiva por perfil horario, rampas, disponibilidad, degradación y pérdidas. Distingue kg producidos, kg almacenados y kg entregados; presión/pureza como requisitos. El oxígeno y calor residual no son ingresos salvo contrato y acondicionamiento. Añade sensibilidad a precio eléctrico, factor de utilización, CAPEX, precio H₂, transporte y demanda contratada.

## Prompt 6 — Economía y modelo de negocio

Construye módulo financiero independiente con CAPEX desglosado, OPEX fijo/variable, reposiciones, impuestos, capital circulante, financiación, ingresos contratados y calendario anual. Define moneda, año base, inflación, vida útil, tasa descuento, coste deuda/equity y valor residual.

Calcula LCOE/LCOW/LCOH, EBITDA, flujo de caja libre, VAN, TIR proyecto/equity, payback y DSCR solo cuando existan datos suficientes. Diferencia economía del proyecto, del accionista y valor socioeconómico. No monetices externalidades ni subproductos sin método y evidencia. Implementa escenarios conservador/base/alto y sensibilidad. Incluye aviso de que estimaciones sin cotización son screening.

Estudia modelos empresariales: software/licencia, ingeniería, desarrollo, integración/O&M y SPV propietaria. Identifica barreras regulatorias, capital, garantías, seguros, referencias, cualificación de proveedores y cliente ancla.

## Prompt 7 — Comparador de modularidad y cartera

Compara las tres configuraciones costera, interior e industrial. Clasifica cada módulo como universal, opcional, geográfico o dependiente de demanda. Identifica interfaces normalizables, rangos de capacidad, modularidad N+1, repuestos, transporte, mantenimiento y ampliación.

Genera una matriz de decisiones con puntuación transparente y análisis de sensibilidad de pesos. No recomendar una localización sin datos. Modela cartera por fases y capital disponible; separar número de estaciones teórico de proyectos financiables. La cifra de 380.000 M€ del libro no es presupuesto disponible ni financiación comprometida.

## Prompt 8 — Revisión independiente y red-team

Revisa el repositorio y el simulador como auditor independiente. Busca errores de unidades, doble conteo, balances abiertos, inventarios imposibles, eficiencia mal aplicada, supuestos ocultos, datos sintéticos presentados como reales, CAPEX/OPEX incompletos, ingresos no contratados y conclusiones exageradas.

Ejecuta tests y crea informe de hallazgos con severidad, evidencia, impacto y corrección. No modificar código hasta entregar primero el informe, salvo que se solicite expresamente. Distingue bugs de software, incertidumbres de ingeniería y riesgos de inversión.
