# SYS-01 — Balance integrado Agua–Solar–Hidrógeno–Bombeo

**Fecha de corte:** 8 de diciembre de 2026  
**Estado:** primera integración de prefactibilidad; no es simulación meteorológica, ingeniería de conexión ni modelo bancable.  
**Unidades:** MW, MWh, m³, kg/t de H₂, salvo indicación.

## 1. Objetivo y regla de frontera

Las seis bases de diseño (electrólisis, desalación, microred BESS, logística H₂, almacenamiento tampón H₂ y bombeo) se evalúan como un único sistema. Cada flujo se contabiliza una sola vez. Se separan:

- potencia instantánea (MW) y energía (MWh);
- capacidad nominal y producción útil;
- agua de alimentación, permeado y salmuera;
- H₂ producido, acondicionado, almacenado y expedido;
- eficiencia de componente y eficiencia de ciclo completo;
- consumo eléctrico de proceso y auxiliares aún no definidos.

No se atribuye al sistema una autosuficiencia renovable ni una operación aislada hasta disponer de series horarias medidas o meteorológicas trazables.

## 2. Bases de diseño heredadas

| Subsistema | Caso de referencia | Parámetro |
|---|---:|---|
| Electrólisis | 100 MW | 52 kWh/kg H₂; 6.000 h/año |
| Desalación SWRO | 20.000 m³/d permeado | 95% disponibilidad; recuperación 45%; 3,5–4,9 kWh/m³ |
| BESS | 20 MW / 80 MWh útiles | 4 h; 85% RTE de referencia |
| Logística H₂ | 2 t/d | 330 d/año; 660 t/año |
| Buffer H₂ | 10 t útiles | 333,3 MWh LHV (33,33 kWh/kg) |
| Bombeo | 50.000 m³ / 200 m | 27,25 MWh potenciales; 21,26 MWh generación bruta al 78% turbina-generador |

Estas magnitudes son escenarios de referencia independientes hasta que este documento demuestra sus compatibilidades. No implican que exista un emplazamiento, conexión, derecho de agua o comprador.

## 3. Balance anual de materia

### 3.1 Hidrógeno

\[
E_{el}=100\ MW\times6.000\ h=600.000\ MWh/año
\]

\[
m_{H2}=600.000.000\ kWh / 52\ (kWh/kg)=11.538.462\ kg/año
\]

Resultado: **11.538 t/año**, equivalente a **31,6 t/día** como media anual (no como producción constante). El factor de utilización del electrolizador respecto a 8.760 h es 68,5%.

### 3.2 Agua para electrólisis

Con 17–22 L/kg H₂ como intervalo de consumo de proceso de referencia:

- 196.154–253.846 m³/año.
- 537–696 m³/día como media anual.
- La cifra estequiométrica de 9 L/kg no sustituye al consumo real de proceso.
- El agua de refrigeración, tratamiento y servicios debe añadirse si queda fuera del límite de 17–22 L/kg adoptado.

### 3.3 Desalación

A 20.000 m³/d de permeado y 95% de disponibilidad:

- Producción: 6,935 hm³/año.
- Alimentación a 45% de recuperación: 44.444 m³/d.
- Salmuera: 24.444 m³/d.
- Electricidad: 24,27–34,00 GWh/año, calculada sobre el permeado producido.

La demanda anual de agua de electrólisis representa aproximadamente **2,8–3,7%** del permeado anual. Por tanto, la desaladora es entre 27 y 35 veces mayor que la demanda de agua de electrólisis de este caso. La diferencia requiere otros consumidores identificados, una capacidad modular/menor o una fase de expansión justificada; no debe contabilizarse como demanda cubierta.

## 4. Desajuste de hidrógeno: producción frente a expedición y buffer

La logística de 2 t/d durante 330 días equivale a 660 t/año, apenas **5,7%** de la producción anual del electrolizador si se comparan 660 t con 11.538 t. La media diaria de producción anual (31,6 t/d) es 15,8 veces la capacidad de expedición de 2 t/d.

El buffer de 10 t equivale a:

- 7,6 horas de producción media anual equivalente del electrolizador;
- 5 días de expedición a 2 t/d;
- no equivale a almacenamiento estacional ni resuelve por sí solo el desajuste anual.

**Condición de cierre:** identificar un offtaker adicional o una cadena de conversión (p. ej. derivado) dimensionada con balance propio, o reducir/etapificar la electrólisis. No asumir que el buffer absorbe producción no vendida.

## 5. Balance eléctrico y potencia de conexión

### 5.1 Consumos conocidos

- Electrólisis: 600 GWh/año.
- Desalación: 24,27–34,00 GWh/año.
- Compresión logística: 1,584 GWh/año para el escenario específico 30→500 bar de la ficha logística; debe recalcularse si la presión final real es 350 bar u otra.
- Total parcial conocido: **625,85–635,58 GWh/año**, antes de auxiliares, bombeos internos, tratamiento adicional, refrigeración no incluida, edificios, pérdidas de transformación y consumos de la red de H₂.

No sumar de nuevo la electricidad de compresión del buffer si está ya incluida en la frontera de la logística; se necesita un diagrama de proceso para eliminar solapes.

### 5.2 Potencia

La potencia nominal del electrolizador (100 MW) domina. La desalación equivale a unos 2,8–4,1 MW medios durante producción, pero el máximo horario y la curva de bombas no están caracterizados. La compresión de 1,584 GWh/año equivale a 0,18 MW medios sobre 8.760 h, aunque su potencia real depende de trenes, almacenamiento intermedio y ventanas de carga.

Por tanto, **100 MW no es una potencia de conexión suficiente demostrada**. La conexión debe dimensionarse con perfil horario simultáneo, potencia de arranque, auxiliares, factor de potencia, N-1, restricciones del nudo y posible exportación. Como cribado, el punto de conexión tendrá que soportar al menos la carga simultánea de 100 MW más desalación y auxiliares; no se fija aquí un valor contractual.

## 6. Almacenamiento y bombeo: servicios diferentes

### BESS 20 MW / 80 MWh útiles

Con RTE 85%, reponer 80 MWh útiles requiere aproximadamente 94,1 MWh de carga, con 14,1 MWh de pérdidas por ciclo. La batería puede desplazar energía y prestar servicios rápidos, pero 4 h no cubren déficits renovables de varios días ni convierten por sí solas la generación variable en suministro firme.

### Bombeo 50.000 m³ / 200 m

La energía potencial ideal es 27,25 MWh; con 78% de rendimiento turbina-generador se obtienen 21,26 MWh brutos en generación. Este 78% no es eficiencia de ciclo completo. La ficha adopta 80% RTE de referencia para bombeo como supuesto de cribado, pendiente de diseño hidráulico y pérdidas reales.

BESS y bombeo no se suman como si fueran capacidad intercambiable: tienen potencias, duraciones, ciclos, restricciones de emplazamiento y eficiencias distintas. El volumen de agua del bombeo tampoco se confunde con agua potable de desalación; se debe definir si es circuito cerrado y su reposición/pérdidas.

## 7. Perfiles horarios: protocolo reproducible

No hay todavía serie de irradiancia, viento, temperatura, demanda, precio o disponibilidad de red asociada a un emplazamiento. Para evitar inventar un perfil “real”, la primera versión del modelo debe usar perfiles horarios **sintéticos de estrés**, claramente etiquetados, y reemplazarlos por datos P50/P90 del emplazamiento antes de una decisión de inversión.

Se requieren 8.760 filas (o 8.784 en año bisiesto) con, como mínimo:

1. timestamp UTC y zona horaria local;
2. solar disponible (MW), viento disponible (MW) y curtailment;
3. electrolizador: consigna, mínimo técnico, rampas, arranques y parada;
4. desalación: carga, almacenamiento de agua y demanda por calidad;
5. BESS: SOC, carga/descarga, potencia y eficiencia;
6. bombeo: estado, caudal, nivel superior/inferior, potencia y pérdidas;
7. producción, buffer, compresión, expedición y demanda H₂;
8. importación/exportación, límites de conexión y precio horario.

**No se ha simulado un año meteorológico** en esta entrega. Las curvas horarias serán escenarios de control, no evidencia de recurso renovable. El modelo debe probar al menos: día solar despejado, secuencia nublada, episodio de viento alto, calma renovable multidiaria, punta de precio, indisponibilidad de red y fallo de un tren.

## 8. Estrategia operativa preliminar

Orden de prioridad propuesto, sujeto a coste y contratos:

1. cubrir servicios críticos y límites de seguridad;
2. mantener agua de proceso en depósito de desacoplamiento;
3. modular la electrólisis según energía renovable firme disponible, mínimo técnico y precio;
4. cargar BESS para desplazamiento intradiario y reserva operativa;
5. programar bombeo cuando exista excedente y capacidad hidráulica, sin comprometer agua de otros usos;
6. producir/almacenar H₂ solo con capacidad de almacenamiento y salida comercial/logística disponible;
7. importar/exportar red según precio, límites y reglas de conexión, sin contabilizar simultáneamente el mismo MWh como renovable autoconsumido y exportado.

La seguridad de suministro, calidad de agua, presión/pureza H₂ y disponibilidad de compradores son restricciones duras, no variables que se resuelvan mediante optimización económica.

## 9. Escenarios mínimos que debe resolver el modelo

| Escenario | Electrólisis | Agua | H₂ salida | Red/almacenamiento | Pregunta |
|---|---|---|---|---|---|
| A — Referencia nominal | 100 MW; 6.000 h/año | SWRO 20.000 m³/d | 2 t/d | BESS 20/80; buffer 10 t | Cuantificar excedentes y cuellos de botella |
| B — Electrolizador etapificado | 25/50/75/100 MW por fases | módulo ajustado a demanda | contratos escalables | conexión incremental | ¿Qué fase minimiza activos ociosos? |
| C — Exportación H₂ ampliada | 100 MW | demanda H₂ + otros usos justificados | ≥ producción neta contratada | compresión, buffer y logística ampliados | ¿Qué infraestructura de salida requiere? |
| D — Renovable limitada | despacho por recurso horario | depósito de agua como desacoplamiento | producción flexible | red + BESS + bombeo | ¿Qué utilización resulta con P90? |
| E — Estrés de red | parada/limitación de importación | servicios críticos | despacho seguro | isla solo si protecciones y control lo permiten | ¿Qué cargas sobreviven y cuánto tiempo? |

## 10. CAPEX/OPEX y sensibilidad

No se publican rangos monetarios agregados sin base homogénea de alcance, año de precios, país, tamaño, contingencia y conexión. El desglose obligatorio será:

- EPC proceso (electrolizador, SWRO, compresores, recipientes);
- BOP y auxiliares (agua, refrigeración, tratamiento, seguridad, control);
- BESS (celdas, PCS, EMS, HVAC, incendio, reposición);
- obra civil e hidráulica del bombeo;
- conexión, subestación, líneas, protecciones y refuerzos de red;
- ingeniería, permisos, suelo, contingencia, propietario y financiación.

Sensibilidades mínimas:
- electricidad: precio horario y coste capturado, no solo media anual;
- agua: coste de captación, tratamiento, bombeo, vertido y oportunidad;
- financiación: WACC, tenor, construcción, inflación y riesgo de demanda;
- utilización: 4.000/6.000/8.000 h de electrólisis y disponibilidad SWRO;
- CAPEX: ±20/±30% como pruebas de estrés (no como intervalo de mercado);
- precio/contrato H₂ y tasa de expedición;
- degradación, reposición y ciclos de almacenamiento.

El coste nivelado debe calcularse por producto (€/kg H₂, €/m³ agua entregada, €/MWh desplazado) y con asignación explícita de costes compartidos. No repartir costes comunes arbitrariamente.

## 11. Hallazgos y decisiones pendientes

1. **Desalación sobredimensionada para electrólisis:** 2,8–3,7% de producción destinada al H₂. Falta demanda de agua restante.
2. **Salida H₂ insuficiente:** 2 t/d frente a 31,6 t/d de producción media anual equivalente.
3. **Buffer pequeño respecto a producción:** 10 t equivale a unas 7,6 h de producción media.
4. **Almacenamiento eléctrico no firme:** BESS de 4 h y bombeo de 21,3 MWh brutos no cubren por sí solos secuencias multidiarias.
5. **Conexión no dimensionada:** falta simultaneidad horaria, auxiliares, N-1 y estudio de red.
6. **Renovable sin perfil de emplazamiento:** no puede calcularse autoconsumo, vertido, curtailment ni firmeza.
7. **CAPEX/OPEX no cerrable:** faltan cotizaciones, localización, alcance EPC y contratos.

## 12. Criterios de aceptación del siguiente modelo

- conservar el balance anual de masa/energía dentro de tolerancias explícitas;
- verificar que cada flujo se cuenta una sola vez;
- no permitir inventario negativo de agua, H₂ o SOC;
- respetar límites de potencia, rampas, mínimos técnicos y disponibilidad;
- registrar importación, exportación y curtailment por separado;
- reproducir 8.760 horas con escenarios identificados y fuentes versionadas;
- producir resultados separados para P50/P90 y estrés;
- incluir pruebas automáticas de balances y unidades.

## 13. Fuentes técnicas heredadas de las fichas

- Enagás, *Observatorio Tecnológico del Hidrógeno 2025*: consumo de agua de proceso de electrólisis y estequiometría.
- NREL, *Annual Technology Baseline 2024*: almacenamiento BESS y bombeo, eficiencias de referencia y supuestos de operación.
- IDAE / IEA: rangos de consumo eléctrico de desalación SWRO.
- UK DESNZ, *Hydrogen Transport and Storage Cost Report*: escenario de energía de compresión 30→500 bar.

Las fuentes concretas, límites y supuestos se mantienen en las seis fichas de diseño enlazadas desde `PLANT_01_18_INSTALLATIONS_AUDIT.md`. Antes de inversión se deben actualizar con datos de emplazamiento, ofertas y normas vigentes.
