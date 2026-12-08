# PLANT-01E — Base de diseño preliminar: almacenamiento tampón de H₂

**Estado:** balance de masa y energía ilustrativo; no diseño de recipientes ni evaluación geológica.

## 1. Unidad funcional

Almacenar hidrógeno para desacoplar producción variable de consumo continuo. La capacidad se expresa en kg útiles y MWh químicos LHV/HHV; nunca como MWh eléctricos equivalentes sin declarar eficiencia de reconversión.

## 2. Caso de referencia

Inventario útil de **10.000 kg H₂**.

| Variable | Valor |
|---|---:|
| Masa útil | 10.000 kg |
| PCI/LHV aproximado | 33,33 kWh/kg |
| Energía química LHV | 333,3 MWh |
| PCS/HHV aproximado | 39,4 kWh/kg |
| Energía química HHV | 394 MWh |
| Autonomía a 2.000 kg/d | 5 días |
| Autonomía a 500 kg/d | 20 días |
| Agua estequiométrica asociada a producir 10 t H₂ | 90 m³ |
| Oxígeno estequiométrico coproducto | 80 t |

El inventario útil no es necesariamente igual a la masa nominal del recipiente/caverna: debe descontarse presión mínima de entrega, cushion gas, límites de presión, temperatura, pureza y disponibilidad. En almacenamiento geológico, la fracción de gas colchón puede ser material y requiere estudio específico.

## 3. Compresión

El consumo de compresión depende de presión de entrada/salida, etapas, temperatura, eficiencia, refrigeración y tecnología. Como cribado, el informe DESNZ estima alrededor de 2,41 kWh/kg para compresión desde 30 a 500 bar en un escenario. Para 10.000 kg, ese orden de magnitud equivale a 24,1 MWh eléctricos por ciclo de llenado, antes de otras auxiliares. No es un valor universal ni se debe aplicar a cavernas de baja presión sin recalcular.

## 4. Tecnología

- Recipientes tipo I–IV: comerciales en distintas presiones/capacidades, pero el coste escala mal para inventarios grandes.
- Cavernas salinas: solución potencial para almacenamiento masivo donde la geología, integridad, estanqueidad, ciclos y permisos lo permiten; no extrapolable a cualquier territorio.
- Minas reutilizadas: no asumir aptitud para H₂ por el hecho de ser subterráneas; exige geología, hidrogeología, revestimiento, corrosión, permeación, fugas, ventilación y seguridad.

No se asigna TRL único. La solución de almacenamiento depende del emplazamiento y del ciclo de operación.

## 5. Seguridad y operación

Análisis de materiales y fragilización, fugas, detección, ventilación, clasificación de zonas, válvulas de aislamiento, alivio, venteo, protección frente a impacto, control de presión/temperatura, inspección y respuesta de emergencia. Para caverna: integridad geomecánica, ciclos de presión, pruebas de estanqueidad y monitorización.

## 6. CAPEX/OPEX

Desglosar almacenamiento, compresión, tratamiento, recipientes/caverna, obra civil, pozos, tuberías, instrumentación, seguridad, conexión, ingeniería, contingencia y gas colchón. OPEX: energía, inspección, mantenimiento, pérdidas/purgas, vigilancia, seguros y reposición. Métrica: €/kg de capacidad útil y €/kg entregado por ciclo, separadas.

## Fuentes

- DESNZ, *Hydrogen Transport and Storage Cost Report*: https://assets.publishing.service.gov.uk/media/659e600b915e0b00135838a6/hydrogen-transport-and-storage-cost-report.pdf
- DOE, *Technical Assessment of Compressed Hydrogen Storage Tank Systems*: https://www.energy.gov/sites/prod/files/2014/03/f9/compressedtank_storage.pdf

**Decisión:** capacidad de 10 t útil como escenario de sistema; tecnología y emplazamiento no seleccionados.
