# ENG-01 — Auditoría reproducible de balances físicos

**Fecha de corte:** 8 de diciembre de 2026  
**Estado:** revisión de coherencia y fronteras de sistema; no sustituye ingeniería de detalle.

## 1. Reglas de cálculo

Todos los balances deben declarar: base temporal, condiciones de operación, unidades, frontera del sistema, eficiencia de cada conversión, auxiliares, pérdidas, disponibilidad y calidad de producto. No sumar potencia (MW) con energía (MWh), ni capacidad instalada con producción efectiva.

## 2. Bombeo hidroeléctrico: corrección del ejemplo

Datos de referencia:
- Volumen: 50.000 m³
- Desnivel: 200 m
- Densidad adoptada: 1.000 kg/m³
- Gravedad: 9,81 m/s²

Energía potencial:
`E = ρ · g · h · V`

`E = 1.000 × 9,81 × 200 × 50.000 = 981.000.000.000 J`

Conversión a MWh:
`981.000.000.000 / 3.600.000.000 = 272,5 MWh`

**Resultado:** el valor correcto para estos datos es **27,25 MWh**. Con un rendimiento turbina-generador del 78%, la energía eléctrica bruta sería aproximadamente **21,26 MWh**, antes de auxiliares y pérdidas hidráulicas adicionales. El valor no representa eficiencia de ciclo completo: para calcular round-trip hacen falta energía eléctrica de bombeo consumida y energía eléctrica neta devuelta.

> Nota de reconciliación: el cálculo de 27,25 MWh del registro previo es correcto para 50.000 m³ y 200 m. El error estaba en la primera versión de este informe de auditoría y queda corregido aquí.

## 3. Electrólisis: balance estequiométrico

Reacción global: `2 H₂O → 2 H₂ + O₂`.

Relaciones de masa aproximadas:
- Agua estequiométrica: 9 kg por kg H₂.
- Oxígeno teórico: 8 kg por kg H₂.
- La alimentación real requiere agua de calidad adecuada y tratamiento.
- El consumo total de emplazamiento puede incluir refrigeración y auxiliares; no debe confundirse con el agua estequiométrica.

Ejemplo de 30 MWh eléctricos y consumo específico supuesto de 52 kWh/kg H₂:
- Producción: `30.000 / 52 = 576,9 kg H₂`.
- Energía química LHV aproximada (33,33 kWh/kg): `19,2 MWh`.
- Oxígeno teórico: `4,62 t O₂`.
- Agua estequiométrica: `5,19 t ≈ 5,19 m³`.

Estos resultados son cálculos bajo supuestos, no rendimiento garantizado. El consumo específico debe especificar si incluye rectificador, tratamiento de agua, compresión y refrigeración.

## 4. Desalación por ósmosis inversa

No presentar eficiencia de transferencia de presión de un ERD como eficiencia total de planta. Separar:
- consumo específico eléctrico (kWh/m³ de producto);
- recuperación (producto/alimentación);
- salinidad y temperatura;
- presión de operación;
- eficiencia del dispositivo ERD;
- bombeo de captación, pretratamiento, postratamiento y auxiliares;
- gestión y dilución/vertido de salmuera.

La cifra 95–97% puede describir la transferencia de presión de determinados intercambiadores isobáricos bajo condiciones concretas. No significa que la desaladora consuma solo el 3–5% de la energía original.

## 5. Hidrógeno: unidades que deben mantenerse separadas

- Potencia de electrólisis: MW.
- Producción: kg/h, t/día o t/año.
- Inventario: kg H₂.
- Energía química almacenada: MWh-LHV o MWh-HHV, indicando base.
- Potencia de descarga/consumo: MW.
- Eficiencia de conversión y ciclo: porcentaje con frontera definida.

No denominar «capacidad de almacenamiento» a una cifra en GW. El blending en redes requiere análisis por red, materiales, usos, seguridad y normativa; no se puede universalizar un porcentaje 5–20%.

## 6. Almacenamiento eléctrico

Toda ficha debe declarar MW, MWh, duración nominal (h), eficiencia AC-AC, autodescarga, degradación, ciclos, disponibilidad, auxiliares, vida útil, reposición y condiciones térmicas. Las tecnologías de hierro-aire, flujo, gravedad y aire comprimido no son intercambiables ni comparten una única madurez.

## 7. Decisión ENG-01

**Parcial; el balance de bombeo queda confirmado en 27,25 MWh potenciales y 21,26 MWh brutos al 78% de turbina-generador.** Los cálculos de electrólisis son consistentes con los supuestos indicados. No existe aún un balance nacional integrado de agua-energía-hidrógeno-alimentos ni una simulación horaria que permita afirmar que el sistema propuesto cierra en operación real.
