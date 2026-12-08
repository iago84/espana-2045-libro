# PLANT-01F — Base de diseño preliminar: bombeo hidroeléctrico reversible

**Estado:** balance reproducible de referencia; no anteproyecto civil ni emplazamiento identificado.

## 1. Caso de referencia

Dos depósitos con volumen activo de 50.000 m³ y salto neto aproximado de 200 m. Potencia/energía se calculan separadamente: el volumen y el salto determinan energía; caudal y equipos determinan potencia y duración.

| Parámetro | Valor |
|---|---:|
| Volumen activo | 50.000 m³ |
| Salto neto | 200 m |
| Densidad de agua | 1.000 kg/m³ |
| g | 9,81 m/s² |
| Energía potencial | 27,25 MWh |
| Eficiencia turbina-generador | 78% (supuesto de ejemplo) |
| Energía eléctrica bruta generada | 21,26 MWh |
| Caudal de turbinación | 1 m³/s (hipótesis) |
| Potencia hidráulica | 1,962 MW |
| Potencia eléctrica aproximada a 78% | 1,53 MW |
| Tiempo para vaciar volumen a 1 m³/s | 13,9 h |
| Energía eléctrica de bombeo | No fijada: depende de bomba, motor, pérdidas y perfil |
| Rendimiento round-trip | No derivable de la eficiencia de turbinación aislada |

Ecuación:
E = ρ × g × V × H = 1.000 × 9,81 × 50.000 × 200 = 98.100.000.000 J = **27,25 MWh**.
Salida bruta = 27,25 × 0,78 = **21,26 MWh**.

Para determinar rendimiento de ciclo completo se necesita medir energía eléctrica de carga y energía eléctrica de descarga en el mismo punto de conexión, incluyendo bombas, motores, transformadores, conducción, auxiliares, pérdidas hidráulicas, evaporación y consumos de control.

## 2. Dimensionamiento hidráulico

A 1 m³/s, la potencia hidráulica ideal es ρgQH = 1,962 MW. La potencia real de bomba debe incluir rendimiento de bomba/motor y pérdidas de carga; el tiempo de bombeo puede diferir del de turbinación si los caudales y rendimientos son distintos. Diseñar tuberías por velocidad, golpe de ariete, cavitación, transitorios, corrosión y pérdidas distribuidas/localizadas.

## 3. Ingeniería civil y ambiental

Requiere topografía, geología, geotecnia, hidrogeología, estabilidad de taludes, impermeabilización, filtraciones, balance hídrico, evaporación, sedimentos, seguridad de presa/depósitos, biodiversidad y evaluación ambiental. No se asume que una mina, cantera o embalse existente sea reutilizable sin inspección y autorización.

## 4. Coste y operación

CAPEX: depósitos/obras, excavación, impermeabilización, tuberías, válvulas, casa de máquinas, bombas/turbinas, motores-generadores, transformadores, conexión, control, accesos, seguridad y mitigaciones. OPEX: inspección civil, mantenimiento electromecánico, energía de bombeo, reposición, agua de reposición, vigilancia y seguros. Evaluar coste €/kW y €/kWh útil por separado; la duración afecta fuertemente al coste específico.

## 5. Madurez y rendimiento

El bombeo hidroeléctrico es tecnología comercial madura. El rendimiento de ciclo completo de referencia NLR 2024 es 80% central dentro de un rango bibliográfico 70–87%; no debe inferirse a partir de una eficiencia turbina-generador del 78%. La instalación concreta conserva incertidumbre de integración, geología y permisos.

## Fuente

NLR, 2024 Annual Technology Baseline, Pumped Storage Hydropower: https://atb.nlr.gov/electricity/2024/pumped_storage_hydropower

**Decisión:** balance de energía y potencia inicial reproducible; sin localización, diseño civil, concesión, coste ni eficiencia de ciclo garantizados.
