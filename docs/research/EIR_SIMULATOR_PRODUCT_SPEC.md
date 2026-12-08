# EIR Simulator — Especificación funcional y técnica del MVP

**Versión:** 0.1 · 2026-12-08 · **Estado:** especificación para implementación TRAE/KiloCode.

## 1. Producto

Aplicación web local-first para configurar, simular, comparar y evaluar técnica y económicamente una Estación Intermodal de Recursos. Debe ser útil tanto para ingeniería preliminar como para estudiar oportunidades de negocio. No es software de diseño certificado ni sustituye herramientas de proceso, hidráulica, estructura, red o seguridad industrial.

## 2. Stack recomendado

- Python 3.12.
- Streamlit para MVP de interfaz rápida, con posibilidad de migrar a frontend React si la interacción y el producto comercial lo justifican.
- FastAPI como API separable cuando el motor se estabilice.
- Pydantic para validación de configuración/unidades.
- NumPy/Pandas para series temporales; Plotly para gráficos interactivos.
- SQLite para escenarios locales y versiones; PostgreSQL opcional en despliegue multiusuario.
- Pytest para pruebas.
- Exportación JSON/CSV/HTML/PDF.
- Docker opcional; debe poder ejecutarse localmente sin Docker.

Mantener motor independiente de la UI: `eir_sim/core`, `eir_sim/modules`, `eir_sim/economics`, `eir_sim/data`, `eir_sim/reporting`, `eir_sim/ui`, `tests`.

## 3. Experiencia de usuario

### Pantalla inicial
- Crear escenario nuevo.
- Abrir escenario.
- Plantillas: EIR-I abstracta, costera, interior, industrial.
- Comparar escenarios.
- Aviso permanente: resultados preliminares; datos sintéticos si no se cargan datos reales.

### Navegación principal
1. Resumen.
2. Emplazamiento y recursos.
3. Agua y captación.
4. Electricidad y renovables.
5. Almacenamiento y microred.
6. Hidrógeno y procesos.
7. Control y emergencias.
8. Simulación horaria.
9. Economía.
10. Comparador.
11. Informe y exportación.

### Interacciones
- Sliders e inputs numéricos con unidades.
- Interruptores para activar/desactivar módulos.
- Presets por tipología, editables.
- Gráficos de perfil horario, inventarios, potencia, producción y demanda.
- Tooltips que expliquen fórmulas, límites y fuente del parámetro.
- Alertas de incompatibilidad y límites físicos.
- Tabla de balance y errores de cierre.
- Guardar como nueva versión; no sobrescribir silenciosamente.
- Exportar configuración, resultados y trazas.

## 4. Modelo de datos

Cada escenario debe incluir:
- `scenario_id`, nombre, descripción, tipología, versión, autor, timestamps.
- Ubicación opcional (lat/lon solo si usuario la introduce; no inventar).
- Perfil de datos: sintético, CSV propio, fuente externa identificada.
- Módulos habilitados y parámetros.
- Unidades, fuente, fecha, incertidumbre y estado de validación por parámetro.
- Límites de sistema, supuestos, horizonte y paso temporal.
- Resultados, alertas, versión de motor y hash de configuración.

Estados de parámetro:
- `measured`: medido y con metadatos.
- `vendor_quote`: cotización/proveedor.
- `official_source`: fuente pública.
- `engineering_assumption`: hipótesis de ingeniería.
- `placeholder`: valor ilustrativo.
No mezclar estados en una misma gráfica sin indicarlo.

## 5. Módulos físicos

### Agua
- Fuente: mar, agua regenerada, red, pozo, lluvia, superficial, ATM/condensado (complementario).
- Captación: caudal nominal, disponibilidad, N+1, ramales, pérdidas, bombeo, TDH, eficiencia.
- Tratamiento: pretratamiento, RO, regeneración avanzada, desinfección y postratamiento.
- Calidad por parámetro y uso: potable, industrial, proceso, riego, contra incendios.
- Depósitos por calidad, volumen bruto/útil, nivel inicial, pérdidas, evaporación y autonomía.
- Salmuera y residuos con caudal, concentración, destino y coste.
- Balance: entrada = producto + rechazo + pérdidas + variación de inventario.

### Energía
- PV, eólica, red, generador auxiliar opcional.
- Perfiles horarios, potencia instalada, factor de capacidad y degradación.
- Cargas: auxiliares, bombeo, tratamiento, RO, compresión, H₂, edificios.
- Transformación, pérdidas, límite de import/export, tarifas y demanda máxima.
- Microred y modos: conectado, isla planificada, isla por fallo, black start y recuperación.
- No permitir que cargas se alimenten de energía inexistente.

### BESS y almacenamiento
- Potencia MW, energía útil MWh, SOC inicial y límites, eficiencia de carga/descarga separadas, autodescarga, degradación, ciclos y reserva.
- Bombeo reversible con altura, volumen, caudal, eficiencia de bomba y turbina, pérdidas y restricciones hidráulicas.
- No confundir MW, MWh, duración, rendimiento turbina-generador y RTE.

### Hidrógeno
- Electrólisis: MW, kWh/kg, rango mínimo, rampas, disponibilidad, degradación y consumo de agua.
- Tratamiento de agua, auxiliares, refrigeración, compresión y acondicionamiento.
- Producción, almacenamiento por presión/tecnología, inventario útil, pérdidas, demanda y expedición.
- Calidad y presión como requisitos comerciales.
- Oxígeno y calor residual son subproductos opcionales; no monetizar sin mercado.

### Control y seguridad
- EMS con prioridades configurables y estrategia de despacho.
- Interlocks conceptuales y estados de fallo.
- Simulación de pérdida de red, pérdida de ramal, parada RO, bomba, BESS, electrolizador y comunicaciones.
- El MVP no sustituye PLC/SCADA ni lógica de seguridad certificada.

## 6. Motor de simulación

- Resolución objetivo inicial: 1 hora, 8.760 filas/año.
- Más adelante: 15 minutos para rampas y servicios de red.
- Perfiles sintéticos reproducibles con seed fija; siempre etiquetados como sintéticos.
- CSV con esquema documentado, timezone, timestamp, unidades, validación y detección de huecos.
- Balance horario y anual de cada vector.
- Estado de inventario explícito.
- Despacho determinista inicial; optimización matemática posterior como motor alternativo.
- Resultados reproducibles a partir de configuración, perfiles y versión de motor.

### Prioridades de despacho configurables
1. Cargas críticas de seguridad/control.
2. Servicios esenciales de agua y bombeo.
3. Demanda contratada.
4. Carga/descarga de almacenamiento según reservas.
5. Electrolizador flexible.
6. Vertido o importación/exportación según tarifa y política.
No imponer un único orden sin permitir configurar criticidad.

### Invariantes
- Inventarios entre 0 y capacidad útil.
- Potencia de cada equipo dentro de rango.
- Producción cero si el equipo no recibe energía/insumo.
- No servir más producto del disponible.
- No producir más que capacidad nominal.
- Cerrar balances dentro de tolerancia numérica documentada.
- No contabilizar energía de batería como generación primaria.
- Evitar doble conteo de electricidad, calor y productos.
- Un corte de red debe producir consecuencias observables.

## 7. Economía

### CAPEX
Equipos, obra civil, depósitos, tuberías, captación, tratamiento, subestación, conexión, BESS, electrolizador, compresores, almacenamiento, seguridad, ingeniería, permisos, contingencia y puesta en marcha. Mostrar base de coste, fecha, moneda, geografía, escala y calidad de evidencia.

### OPEX
Electricidad, agua, químicos, membranas, stacks, mantenimiento, personal, seguros, alquiler, logística, análisis, residuos, tasas, licencias, reposición y financiación.

### Ingresos
Agua por calidad y volumen vendido; electricidad exportada o ahorro frente a compra; H₂ por kg entregado y especificación; calor/frío; servicios de flexibilidad; operación/mantenimiento; software. Ingresos solo activados con precio, volumen vendible y contrato/supuesto explícito.

### Indicadores
LCOE, LCOW, LCOH; margen bruto/EBITDA; flujo de caja; VAN; TIR proyecto y equity; payback; DSCR; coste de capital; sensibilidad. Explicar fronteras de sistema y no comparar costes incompatibles.

### Escenarios
Conservador/base/alto; estrés de precio eléctrico, CAPEX, retraso, utilización, demanda, tipo de interés, inflación, degradación y disponibilidad. Monte Carlo como fase posterior, con distribuciones justificadas.

## 8. Dashboard

Resumen de KPIs:
- Disponibilidad y horas de servicio.
- Agua producida/servida/no servida.
- H₂ producido/entregado/no servido.
- Renovable, importación, exportación, vertido y consumo.
- SOC mínimo/final y autonomía por servicio.
- Energía específica por producto.
- Balance de masa y energía.
- CAPEX/OPEX anual, ingresos, EBITDA, flujo, VAN/TIR cuando proceda.
- Riesgos, alertas, calidad de datos y confianza.

Gráficos: Sankey/diagrama de flujo, potencia apilada, SOC, inventario de agua/H₂, producción-demanda, perfil estacional, waterfall de CAPEX/OPEX, sensibilidad tornado y comparador.

## 9. Entregables del MVP
- App ejecutable localmente.
- README de instalación Windows/WSL/Linux.
- Datos demo sintéticos y CSV de ejemplo.
- Motor separado de UI.
- 3 presets comparables.
- Exportación JSON/CSV/HTML.
- Tests unitarios e invariantes.
- Informe de ejemplo con disclaimers.
- Capturas de UI y guía de uso.
- No desplegar públicamente en primera fase.

## 10. Criterios de aceptación
1. Arranca en Windows/WSL con un comando documentado.
2. Cambiar parámetros recalcula resultados.
3. Tres presets se pueden comparar en una vista.
4. 8.760 horas completas, sin NaN ni estados imposibles.
5. Tests cubren balances, inventarios, cortes, indisponibilidad y límites.
6. Resultados y supuestos se exportan y reproducen.
7. Economía no oculta CAPEX/OPEX faltantes ni fabrica rentabilidad.
8. La UI marca datos sintéticos/estimados/reales.
9. Ninguna salida se presenta como diseño certificado.
10. La versión inicial puede utilizarse para preparar un estudio de viabilidad, no para autorizar construcción.
