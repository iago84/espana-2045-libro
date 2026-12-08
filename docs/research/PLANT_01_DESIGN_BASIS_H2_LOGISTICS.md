# PLANT-01D — Base de diseño preliminar: suministro portuario de H₂

**Estado:** referencia de logística; no proyecto de bunkering ni instalación autorizada.

## 1. Caso de referencia

Se dimensiona una estación terrestre para **2.000 kg/día** de H₂ entregado a vehículos industriales o equipos portuarios, como escala de estudio. No implica demanda real en ningún puerto.

| Variable | Base |
|---|---:|
| Entrega nominal | 2.000 kg/d |
| Operación anual | 330 d/año |
| Entrega anual | 660 t/año |
| Presión de almacenamiento/dispensado | 350 bar para caso pesado; validar flota y protocolo |
| Consumo de compresión | 2,4 kWh/kg como valor de cribado para compresión 30→500 bar en fuente UK; adaptar a presión y arquitectura reales |
| Electricidad anual de compresión | 1,584 GWh/año |
| Almacenamiento útil | Definir por horas de autonomía y perfil de entrega; no fijado sin patrón de repostaje |

No se debe trasladar el consumo 30→500 bar a una estación de 350 bar ni desde otra presión de entrada sin recalcular el ciclo. Añadir refrigeración, preenfriamiento, bombas, control, ventilación y servicios auxiliares.

## 2. Arquitectura funcional

Recepción desde tubería, producción in situ o trailers; secado y purificación; compresión multietapa; almacenamiento en cascada; dispensadores y medición fiscal; sistema de control, detección, ventilación, ESD, alivio, venteo seguro y protección contra impacto. Si se propone bunkering marítimo, requiere estudio independiente de transferencia buque-tierra, mangueras, brazos, zonas de seguridad, compatibilidad naval y reglas de autoridad portuaria.

## 3. Demanda y logística

La demanda debe acreditarse con flotas identificadas, kg/día por vehículo, ventanas de repostaje, consumo estacional, contratos take-or-pay y alternativa energética. La estación de 2 t/d no se justifica por el tráfico total del puerto ni por anuncios de proyectos. Evaluar primero batería eléctrica, conexión a red, combustibles renovables y H₂ según uso final y ciclo operativo.

## 4. CAPEX/OPEX

CAPEX: recepción, compresión, almacenamiento, dispensadores, refrigeración, obra, seguridad, medición, conexión y permisos. OPEX: coste de H₂ en puerta, pérdidas, electricidad de compresión, mantenimiento, inspecciones, personal, seguros y baja utilización. La utilización es factor dominante: coste/kg entregado = coste anualizado total / kg efectivamente dispensados.

## 5. Riesgos y permisos

Seguridad de proceso, ATEX, equipos a presión, separación, ventilación, detección, materiales compatibles, gestión de fugas, formación y plan de emergencia. En puerto, coordinar con autoridad portuaria, Capitanía, bomberos, operador y plan de autoprotección. No se declara viable sin HAZID/HAZOP, QRA y estudio de compatibilidad.

## Fuente

UK Department for Energy Security and Net Zero, *Hydrogen Transport and Storage Cost Report*, anexo de compresión: https://assets.publishing.service.gov.uk/media/659e600b915e0b00135838a6/hydrogen-transport-and-storage-cost-report.pdf

**Decisión:** referencia de dimensionamiento para evaluación de demanda; no se asigna puerto, cliente ni coste de inversión.
