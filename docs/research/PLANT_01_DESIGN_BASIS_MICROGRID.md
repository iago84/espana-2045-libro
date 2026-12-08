# PLANT-01C — Base de diseño preliminar: microred y BESS

**Estado:** referencia de ingeniería conceptual; no estudio de conexión ni diseño de protecciones.

## 1. Caso de referencia

Microred con 20 MW de potencia máxima de descarga y 80 MWh nominales DC/AC según frontera contractual, duración nominal de 4 h. Para evitar ambigüedad, en la contratación se especificará si 80 MWh es capacidad DC instalada, energía AC entregable al inicio de vida o energía garantizada al final de vida.

| Parámetro | Base preliminar |
|---|---:|
| Potencia BESS | 20 MW |
| Energía nominal | 80 MWh |
| Duración | 4 h |
| Eficiencia round-trip AC-AC | 85% como referencia bibliográfica |
| Energía útil de descarga al inicio de vida | 80 MWh nominales (20 MW × 4 h) |
| Energía requerida de carga a 85% RTE | 94,1 MWh |
| Ciclos equivalentes | 1/día como escenario, no obligación |
| Energía descargada anual teórica | 29,2 GWh/año (80 MWh × 365) |
| Potencia crítica | Por determinar con curva de carga y N-1 |

Con 80 MWh útiles de descarga y 85% AC-AC RTE, la energía de carga requerida es 80/0,85 = 94,1 MWh y las pérdidas por ciclo son 14,1 MWh. Los 80 MWh útiles deben garantizarse en el punto de conexión y con el estado de salud/temperatura contractual.

## 2. Arquitectura

BESS LFP en contenedores, PCS bidireccionales, transformadores, switchgear, protección, BMS, EMS, HVAC, detección y supresión de incendios, SCADA y comunicaciones. La microred requiere control jerárquico (dispositivos, microgrid controller, EMS), medida sincronizada, gestión de cargas y estrategia de operación conectada/isla. La batería no crea por sí sola capacidad firme renovable ni resiliencia sin combustible/respaldo, black start y coordinación de protecciones.

## 3. Servicios y dimensionamiento

Definir servicio principal: peak shaving, arbitraje, reserva, control de frecuencia/tensión, ramp-rate, respaldo de carga crítica o combinación. No sumar simultáneamente servicios que demanden la misma potencia/energía. Dimensionar con perfiles de carga al menos horarios y, para servicios rápidos, datos de segundos/minutos. Simular escenarios estacionales y contingencias.

## 4. Vida y OPEX

El ATB NLR 2024 utiliza 85% round-trip para LIB utility-scale, un ciclo/día como supuesto de referencia y O&M fijo que incorpora augmentación para mantener capacidad durante vida modelada. No asumir 15 años sin degradación ni coste de reposición nulo. Modelar degradación por temperatura, DoD, C-rate, ciclos, calendario y estrategia de operación; prever augmentación y sustitución.

## 5. Seguridad, red y ciberseguridad

Estudio de cortocircuito, coordinación selectiva, anti-islanding, protecciones, calidad de onda, puesta a tierra, arco eléctrico, separación contra incendios, acceso de bomberos, ventilación y detección de gases. Segmentar OT/IT, identidad y acceso remoto, inventario de activos, gestión de parches, registro de eventos y operación segura ante pérdida de comunicaciones. Requiere requisitos de conexión y código de red aplicables al emplazamiento.

## 6. Coste

CAPEX debe expresarse en €/kW y €/kWh con fecha, frontera y duración, incluyendo batería, PCS, BOS, EPC, conexión, suelo, seguridad y contingencia. OPEX incluir augmentación, HVAC, seguros, inspecciones, software, telecomunicaciones, mantenimiento y coste de energía de carga. No trasladar sin ajuste los costes ATB estadounidenses a España.

## Fuente principal

NLR, 2024 Annual Technology Baseline, utility-scale battery storage: 2–10 h, LFP/NMC, modelo bottom-up y 85% RTE: https://atb.nlr.gov/electricity/2024/utility-scale_battery_storage

**Decisión:** base 20 MW/80 MWh para simulación y solicitud de ofertas; pendiente perfil de carga, punto de conexión, garantías, estudio contra incendios y coste instalado local.
