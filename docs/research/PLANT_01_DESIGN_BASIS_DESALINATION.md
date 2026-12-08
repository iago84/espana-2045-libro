# PLANT-01B — Base de diseño preliminar: desalación por ósmosis inversa

**Estado:** caso de referencia cuantificado; no constituye proyecto de captación, vertido ni abastecimiento.

## 1. Frontera

Planta SWRO para agua de mar. La frontera energética debe declarar captación, pretratamiento, bombas de alta presión, ERD, postratamiento, bombeo de salmuera y servicios. No mezclar consumo de tren de membranas con consumo total de planta ni con transporte de agua al usuario.

## 2. Caso de referencia

Se adopta **20.000 m³/día de permeado** como tamaño ilustrativo.

| Variable | Hipótesis |
|---|---:|
| Producción de permeado | 20.000 m³/d |
| Disponibilidad operativa | 95% |
| Recuperación de diseño | 45% (hipótesis a validar por salinidad y pretratamiento) |
| Alimentación de mar a 45% recuperación | 44.444 m³/d |
| Salmuera | 24.444 m³/d |
| Consumo eléctrico total | 3,5–4,9 kWh/m³ (sensibilidad de diseño, no valor garantizado) |
| Energía diaria a plena producción | 70–98 MWh/d |
| Producción anual a 95% disponibilidad | 6,935 hm³/año |
| Energía anual correspondiente | 24,27–34,0 GWh/año |

Balance de agua a 45% recuperación:
- Alimentación = producto / recuperación = 20.000 / 0,45 = 44.444 m³/d.
- Salmuera = alimentación – producto = 24.444 m³/d.
- La salinidad de rechazo no se fija sin caracterización del agua de captación, química y recuperación real.

Si la disponibilidad anual es 95%, la producción media anualizada es 20.000 × 365 × 0,95 = **6,935 millones m³/año**. La energía se calcula aplicando SEC a la producción efectivamente entregada. El bombeo de impulsión fuera de planta debe añadirse según desnivel, distancia, diámetro, presión y pérdidas.

## 3. Calidad y proceso

Pretratamiento según turbidez, algas, materia orgánica y SDI: filtración convencional, medios, ultrafiltración u otra solución validada. Membranas SWRO en etapas; ERD isobárico; remineralización y ajuste de pH; desinfección; depósito de agua producto. La potabilidad depende de cumplimiento de RD 3/2023 y controles de operador, no solo de TDS de permeado.

## 4. Energía y recuperación

IDAE recoge para el parque español de referencia 4,3 kWh/m³ de ósmosis más 0,6 kWh/m³ para captación y pre/postratamiento en su estimación nacional. IEA publica un rango de 2,5–6 kWh/m³ para SWRO con etapas incluidas según condiciones. Para este estudio se emplea 3,5–4,9 kWh/m³ como intervalo de sensibilidad inicial; sustituirlo por garantía de proveedor y diseño hidráulico. La eficiencia del intercambiador de presión no es el ahorro global de la planta.

## 5. Riesgos y emplazamiento

- Ecología marina, captación de organismos, salmuera, químicos y difusor.
- Corrosión, biofouling, incrustación, ensuciamiento y vida de membranas.
- Demanda real, depósitos, conducción, energía firme y tarifa.
- Vulnerabilidad de toma, emisario, costa y riesgos climáticos.
- Autorización de ocupación de dominio público marítimo-terrestre, evaluación ambiental y vertido.

## 6. CAPEX/OPEX

CAPEX por paquetes: captación, emisario, pretratamiento, trenes RO, ERD, postratamiento, almacenamiento, bombeo de impulsión, conexión, obra civil, laboratorio, control y contingencia. El coste de conducción puede superar la diferencia entre tecnologías de proceso y debe cotizarse aparte. OPEX: electricidad, reactivos, membranas, limpieza, reposición, gestión de residuos, personal, mantenimiento, seguros y canon/agua. Publicar €/m³ solo con producción vendible, coste anualizado, vida útil, tasa de descuento y frontera declarada.

## Fuentes

- IDAE, *Water supply and purification services*: https://idae.es/en/technologies/energy-efficiency/services/water-supply-and-purification-services
- IEA, *Wired for water: How electrification is transforming desalination* (2026): https://www.iea.org/commentaries/wired-for-water-how-electrification-is-transforming-desalination
- Estudio revisado por pares, *Practical minimum energy use of seawater reverse osmosis*: https://doi.org/10.1016/j.joule.2024.08.005
- RD 3/2023, criterios técnico-sanitarios de agua de consumo: https://www.boe.es/eli/es/rd/2023/01/10/3

**Decisión:** escala y balance de masa/energía iniciales establecidos; falta emplazamiento, calidad de agua, hidráulica, permisos, contrato de suministro y presupuesto EPC.
