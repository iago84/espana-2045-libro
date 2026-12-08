# PLANT-01 — Auditoría de las 18 fichas de instalaciones

**Fecha de corte:** 8 de diciembre de 2026  
**Estado:** revisión estructural y de suficiencia documental; no es ingeniería de detalle.

## 1. Resultado ejecutivo

Se han inspeccionado las 18 fichas del directorio `docs/book/technical-installations/`. Su extensión se sitúa entre **194 y 222 palabras** por ficha, con diez encabezados estructurales por ficha. Ninguna ficha contiene URLs de fuentes en su propio cuerpo. El formato actual sirve como ficha conceptual de catálogo, pero no como memoria técnica, anteproyecto, estudio de viabilidad ni base de contratación.

La presencia de diez encabezados no acredita que exista información cuantificada detrás de ellos. El inventario `technical/plants/catalog-index.json` ya declara las 18 instalaciones como no auditadas y con madurez pendiente; se mantiene esa cautela.

## 2. Inventario revisado

| ID | Instalación | Diagnóstico |
|---|---|---|
| 01 | Planta electrolizadora de H₂ verde | Falta escala MW, perfil eléctrico, kg/día, agua total, compresión, almacenamiento, pureza, conexión y balance de masa/energía |
| 02 | Potabilización y desalinizadora OI + UV + ERD | Falta salinidad/diseño, recuperación, kWh/m³, calidad, salmuera, captación, vertido y coste |
| 03 | Biomasa y astillas | Falta radio de suministro, humedad, toneladas/año, PCI, rendimiento, emisiones, cenizas y sostenibilidad forestal |
| 04 | Acuicultura y criadero | Falta especie, toneladas/año, FCR, agua, mortalidad, bioseguridad, energía, efluentes y demanda |
| 05 | Astillero offshore | Falta cartera de producto, capacidad de fabricación, diques, grúas, cadena de suministro, permisos y CAPEX |
| 06 | Microred y baterías | Falta curva de carga, MW/MWh, duración, química, eficiencia AC-AC, control, protecciones y conexión |
| 08 | Industria verde | Agrupa acero, amoníaco, bioplásticos y sales/cal: requiere separar procesos y balances por producto |
| 10 | Mina reutilizada / almacenamiento | Falta geotecnia, hidrogeología, estabilidad, volumen útil, potencia, energía, eficiencia y seguridad |
| 12 | Biorrefinería de algas y CO₂ | Falta especie, productividad, superficie, nutrientes, balance de carbono, separación, energía y mercado |
| 17 | Estación/puerto H₂ | Falta kg/día, presión, almacenamiento, compresión, seguridad ATEX, demanda y trazado logístico |
| 23 | Energía azul PRO y minerales | Falta gradiente salino, caudal, potencia neta, membranas, ensuciamiento y balance económico de extracción |
| 24 | Solar flotante/agrivoltaica/WEC + desalación | Son cuatro subsistemas con perfiles distintos; requiere arquitectura de integración y balances independientes |
| 26 | Gasificación + CHP + CO₂ + calor | Falta composición y origen de biomasa/residuo, gas limpio, eficiencia, emisiones y destino del CO₂ |
| 28 | Estabilización de red | Falta servicio de red concreto, MW, MWh, respuesta, disponibilidad, conexión y remuneración |
| 29 | Almacenamiento colchón H₂ | Falta geología/recipiente, presión, inventario kg, caudal, pureza, ciclos, pérdidas y seguridad |
| 31 | Hierro-aire, flujo, gravedad y aire comprimido | No agrupar tecnologías incompatibles en una única ficha: requieren fichas independientes por tecnología |
| 33 | Bombeo e hidráulica de precisión | Falta salto, caudal, volumen, potencia de bomba/turbina, eficiencia de ciclo, pérdidas y restricciones hidráulicas |
| 36 | Microgeneración descentralizada | Falta tecnología, potencia por unidad, número de unidades, perfil, factor de capacidad, conexión y O&M |

## 3. Plantilla mínima obligatoria para cada ficha

Cada instalación deberá incluir:

1. **Función y frontera:** servicio prestado, producto y límites del sistema.
2. **Escala:** MW eléctricos/térmicos, MWh, m³/día, t/año, kg/día u otra unidad física pertinente.
3. **Entradas:** agua, energía, materias primas, reactivos, suelo y personal.
4. **Salidas:** producto útil, pérdidas, residuos, emisiones, efluentes y calor.
5. **Balance:** ecuaciones, supuestos, auxiliares, disponibilidad y rango de incertidumbre.
6. **Tecnología:** proveedor/clase tecnológica, TRL por componente y madurez de integración.
7. **CAPEX/OPEX:** año de precios, alcance, contingencia, reposición y fuente.
8. **Territorio:** criterios de emplazamiento, agua, red, suelo, riesgos y alternativas.
9. **Permisos:** evaluación ambiental, agua, industria, seguridad, urbanismo y conexión.
10. **Riesgos:** técnicos, financieros, regulatorios, ambientales, sociales y de cadena de suministro.
11. **Evidencia:** fuente primaria, demostrador, rendimiento real, fecha y límites.
12. **Puerta de decisión:** investigación, piloto, demostración, inversión condicionada o descartada.

## 4. Reglas de madurez

No asignar un TRL único a un sistema híbrido sin separar componentes. Para cada componente indicar la evidencia que justifica el TRL y, aparte, el grado de integración. Una tecnología comercial no demuestra que la configuración propuesta sea comercial ni que sea viable en el emplazamiento español considerado.

## 5. Orden de profundización

**Primera prioridad:** 01 electrólisis, 02 desalación, 06 microred/baterías, 17 logística H₂, 29 almacenamiento H₂ y 33 bombeo.  
**Segunda prioridad:** 08 industria verde, 10 mina/almacenamiento, 23 energía azul, 24 integración renovable/desalación y 31 almacenamiento de larga duración.  
**Tercera prioridad:** 03 biomasa, 04 acuicultura, 05 astillero, 12 algas/CO₂, 26 gasificación/CHP, 28 servicios de red y 36 microgeneración.

## 6. Decisión PLANT-01

**No cerrado.** Las 18 fichas deben conservarse como conceptos de cartera. No deben presentarse como proyectos seleccionados, emplazados, presupuestados ni técnicamente validados. El siguiente paso correcto es ampliar cada ficha con cálculos y evidencia, no añadir prosa promocional.


## 7. Entregables de ingeniería de la primera tanda

Se han creado seis bases de diseño cuantificadas para las instalaciones prioritarias. Incluyen fronteras de sistema, balances reproducibles, hipótesis de operación, riesgos, permisos y método de coste. No se asignan importes CAPEX/OPEX cerrados donde faltan cotizaciones, geografía, conexión y alcance EPC.

- [Electrólisis 100 MW](PLANT_01_DESIGN_BASIS_ELECTROLYSIS.md)
- [Desalación SWRO 20.000 m³/d](PLANT_01_DESIGN_BASIS_DESALINATION.md)
- [Microred BESS 20 MW / 80 MWh](PLANT_01_DESIGN_BASIS_MICROGRID.md)
- [Logística portuaria H₂ 2 t/d](PLANT_01_DESIGN_BASIS_H2_LOGISTICS.md)
- [Almacenamiento tampón H₂ 10 t](PLANT_01_DESIGN_BASIS_H2_BUFFER.md)
- [Bombeo reversible 50.000 m³ / 200 m](PLANT_01_DESIGN_BASIS_PUMPED_HYDRO.md)

La fase siguiente debe integrar estos balances en un caso de sistema único y contrastar perfiles horarios, simultaneidad de demanda, almacenamiento y costes de conexión.


## 8. Integración de las seis instalaciones prioritarias

Se ha añadido [SYS-01 — Balance integrado Agua–Solar–Hidrógeno–Bombeo](SYS_01_INTEGRATED_WATER_SOLAR_HYDROGEN_PUMPED_STORAGE.md). El primer balance identifica tres incompatibilidades cuantitativas que deben resolverse antes de dimensionar el conjunto: producción de H₂ muy superior a la salida portuaria de referencia; buffer de 10 t insuficiente para desacoplar producción y expedición; y desaladora muy superior a la demanda de agua de la electrólisis. La potencia de conexión y los perfiles horarios siguen abiertos por falta de datos de emplazamiento.

La integración no cierra PLANT-01 ni acredita viabilidad. El siguiente paso es implementar el despacho horario de 8.760 horas con perfiles de recurso y demanda trazables, límites de equipos, almacenamiento, red y escenarios P50/P90.
