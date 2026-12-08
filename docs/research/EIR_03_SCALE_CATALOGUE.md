# EIR-SCALE — Tipologías, capacidades y crecimiento modular

**Versión:** 0.1 · **Estado:** rangos conceptuales para cribado.

## 1. Regla de escalado

Las capacidades de cada familia no tienen por qué crecer en proporción. El tamaño de desalación lo determina la demanda de agua y la fuente; el de electrólisis, la electricidad renovable y el contrato de H₂; el BESS, el servicio de potencia/duración; el H₂, los días de autonomía y la logística; las cisternas, el perfil de demanda y seguridad hídrica.

## 2. Cuatro tipologías candidatas

| Tipo | Renovables instaladas (objetivo) | Tratamiento/desalación | Electrólisis | BESS | Agua almacenada útil objetivo |
|---|---:|---:|---:|---:|---:|
| EIR-S local | 1–5 MW | 0,5–2 mil m³/d | 0–5 MW | 4–20 MWh | 1–5 mil m³ |
| EIR-M comarcal | 10–30 MW | 5–20 mil m³/d | 0–20 MW | 20–80 MWh | 10–50 mil m³ |
| EIR-I industrial | 100–300 MW | 20–50 mil m³/d | 100–300 MW | 80–400 MWh | 50–200 mil m³ |
| EIR-X estratégica | 500–1.000+ MW | 50–100 mil m³/d | 300–1.000 MW | 0,5–4 GWh (a validar) | 200 mil–1 hm³ |

**Advertencia:** estos intervalos no garantizan autosuficiencia. En especial, una potencia renovable instalada igual a la potencia del electrolizador no asegura 6.000 horas anuales. La configuración de renovables debe simularse por ubicación y puede requerir múltiplos de potencia, red y/o almacenamiento.

## 3. Producción teórica de H₂

Usando exclusivamente como comparación homogénea 6.000 h/año y 52 kWh/kg:
- 1 MW: 115,4 t/año.
- 5 MW: 576,9 t/año.
- 20 MW: 2.307,7 t/año.
- 100 MW: 11.538 t/año.
- 300 MW: 34.615 t/año.
- 500 MW: 57.692 t/año.
- 1.000 MW: 115.385 t/año.

Son valores aritméticos condicionados a horas y consumo específico, no previsiones de producción ni ventas.

## 4. Crecimiento por bloques

- **S:** 1 MW de electrólisis / skids de agua 0,5–2 mil m³/d / BESS en contenedores.
- **M:** módulos de 5–10 MW de electrólisis; trenes RO paralelos; depósitos C-100/C-250/C-500.
- **I:** trenes de 25–50 MW agrupados a 100–300 MW; desalación 2–5 trenes; BESS por bloques de potencia y energía.
- **X:** complejos multibloque con subestación propia, múltiples líneas de proceso y almacenamiento escalonado.

No se fija un único tamaño de contenedor o tren industrial: se especificará según fabricante, mantenimiento, repuestos y transporte.

## 5. Ampliación vertical

La expansión se modela en tres ejes:
- **Horizontal:** añadir trenes paralelos, depósitos y patios.
- **Vertical ligera:** añadir salas, pasarelas, módulos de membranas, cubierta FV y servicios, si la estructura está preparada.
- **Subterránea:** galerías y cisternas solo cuando geotecnia, nivel freático, inundabilidad, ventilación y coste lo permitan.

Cada masterplan reservará:
- 20–35% de parcela como banda de expansión preliminar, a validar por normativa y configuración;
- conexiones ciegas de agua, energía y datos;
- bahías futuras de transformadores y bombas;
- huecos de izado;
- potencia y espacio para nuevas líneas;
- cimentaciones calculadas para cargas futuras identificadas.

La reserva de suelo del 20–35% es una pauta de planificación, no una norma universal.

## 6. Escalado de agua

Una planta de 20.000 m³/día no es automáticamente adecuada para un electrolizador de 100 MW. El consumo de agua del H₂ de referencia es 537–696 m³/día promedio. El resto debe justificarse por demanda externa, redundancia, estacionalidad o reserva.

Dimensionar agua en m³/día, almacenamiento en m³ y distribución en m³/h; no confundir capacidad de tratamiento con volumen de reserva.

## 7. Escalado de BESS

Especificar siempre:
- MW de potencia;
- MWh útiles;
- duración = MWh/MW;
- eficiencia ida-vuelta;
- degradación, disponibilidad, temperatura y vida;
- servicios de red y reserva.

La referencia 20 MW/80 MWh significa 4 horas a potencia nominal, no autonomía total de la estación.

## 8. Hidrógeno

Dimensionar almacenamiento por demanda contratada y días de interrupción, no por porcentaje de potencia del electrolizador. Separar buffer de proceso, almacenamiento logístico y reserva estratégica. El almacenamiento geológico requiere geología, integridad, pureza, ciclos, pozos, permisos y análisis de riesgo; no se presume disponible en todos los territorios.
