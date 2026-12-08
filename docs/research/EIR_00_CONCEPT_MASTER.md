# EIR-00 — Estaciones Intermodales de Recursos (EIR)
## Programa conceptual ESPAÑA 2045

**Versión:** 0.1 · **Fecha:** 2026-12-08 · **Estado:** concepto de prefactibilidad, no proyecto ejecutivo.

## 1. Propósito

Una Estación Intermodal de Recursos (EIR) integra captación, conversión, almacenamiento y distribución de agua, electricidad, hidrógeno y energía térmica en una plataforma modular. Puede operar conectada a redes, en modo isla o en modo híbrido con capacidad de transición segura.

La EIR no crea recursos ex nihilo ni elimina las restricciones físicas. Convierte recursos locales y energía primaria renovable en servicios almacenables y distribuibles, reduciendo vulnerabilidades ante sequías, fallos de red y concentración de infraestructuras.

## 2. Principios de diseño

1. **Primero la demanda:** dimensionar por usuarios, perfiles horarios, calidad y criticidad; no por capacidad máxima de catálogo.
2. **Modularidad real:** trenes paralelos, válvulas de aislamiento, colectores segmentados, conexiones normalizadas y espacio de expansión.
3. **Separación de riesgos:** agua, electricidad, baterías, hidrógeno, alta presión y público no comparten recintos incompatibles.
4. **Crecimiento previsto:** reservar suelo, corredores, subestaciones, cimentación y capacidad hidráulica/eléctrica desde la fase inicial.
5. **Balance completo:** contabilizar auxiliares, pérdidas, bombeos, compresión, tratamiento, purgas y disponibilidad.
6. **Recurso local antes que tecnología:** no instalar desalación donde el agua dulce sostenible o la reutilización sean mejores; no instalar H₂ sin demanda y logística.
7. **Resiliencia, no aislamiento dogmático:** la conexión a red puede aportar estabilidad; la autonomía se mide en horas/días y servicios críticos cubiertos.
8. **Impacto ambiental desde el diseño:** captación marina, salmuera, biodiversidad, ruido, suelo, agua y ciclo de vida.

## 3. Familias de módulos

- **WAT:** captación, pretratamiento, desalación, potabilización y reutilización.
- **RAIN:** cubiertas, marquesinas, drenajes sostenibles y almacenamiento de lluvia.
- **ATM:** recuperación de condensados de climatización y captación atmosférica complementaria.
- **REN:** fotovoltaica, solar térmica, eólica y conexión a otras renovables.
- **ELEC:** transformación, rectificación, microred, protección y control.
- **BESS:** almacenamiento electroquímico.
- **H2:** electrólisis, acondicionamiento, compresión, almacenamiento y expedición.
- **THERM:** recuperación, almacenamiento y distribución térmica.
- **CIST:** depósitos modulares de agua por calidad/uso.
- **PHS:** bombeo reversible únicamente donde topografía, geología y permisos lo hagan viable.
- **LOG:** puntos de carga, conducciones y transporte multimodal.
- **CTRL:** SCADA/EMS, medición, ciberseguridad, gemelo digital y mantenimiento predictivo.

## 4. Topología física

La EIR se organiza en cinco zonas:

1. **Frente de recurso:** tomas marinas/lluvia/agua recuperada y control de entrada.
2. **Núcleo de proceso:** tratamiento, desalación y procesos industriales.
3. **Núcleo de almacenamiento de agua:** depósitos compartimentados, preferentemente a nivel de suelo o bajo rasante solo tras estudio geotécnico.
4. **Patio energético separado:** transformadores, BESS, compresión y almacenamiento H₂ con distancias y protecciones reglamentarias.
5. **Interfaz logística:** salida de agua, electricidad, H₂, calor y subproductos con medición comercial.

El concepto de «estadio-cisterna» se interpreta como una cubierta o edificio de servicios sobre un conjunto de depósitos independientes, no como una piscina masiva bajo un edificio ocupado. La estructura portante y los depósitos deben tener cálculo, juntas, accesos, ventilación, detección de fugas y sectorización propios.

## 5. Estadio-cisterna y cubos

Módulos geométricos iniciales para estudio:
- C-100: 5 × 5 × 4 m = 100 m³ brutos.
- C-250: 10 × 5 × 5 m = 250 m³ brutos.
- C-500: 10 × 10 × 5 m = 500 m³ brutos.
- C-1K: 20 × 10 × 5 m = 1.000 m³ brutos.

El volumen útil será menor por resguardo, sedimentos, accesos, elementos estructurales y volumen no bombeable. Los módulos deben agruparse por calidad: agua bruta, permeado, agua potable, agua industrial, agua contra incendios y agua recuperada. Nunca conectar entre sí sin tratamiento y control sanitario.

## 6. Crecimiento vertical: límites y oportunidades

El crecimiento vertical es una estrategia de ocupación de suelo, no una multiplicación gratuita de capacidad. Es apropiado para:
- salas eléctricas y control en entreplantas;
- bastidores de membranas y skids de proceso, si fabricante y estructura lo permiten;
- galerías de tuberías, pasarelas y bandejas técnicas;
- cubiertas fotovoltaicas, marquesinas y estructuras ligeras;
- módulos de tratamiento en edificios industriales de varias plantas.

No debe suponerse apilamiento libre de grandes depósitos de agua. Un tanque de 1.000 m³ contiene aproximadamente 1.000 toneladas de agua antes de añadir estructura. La carga, sismo, viento, asentamientos, empuje hidrostático y consecuencias de rotura condicionan la solución. Los depósitos grandes suelen ser más razonables a nivel de suelo o semienterrados, sujetos a geotecnia y nivel freático.

**Regla de diseño:** verticalizar procesos y servicios ligeros; almacenar grandes volúmenes principalmente en depósitos bajos, distribuidos y accesibles. Toda futura planta superior debe estar contemplada en cálculo de cimentación, estructura, protección contra incendios y rutas de evacuación desde la fase cero.

## 7. Captación marina distribuida y muelles técnicos

Se estudiará un sistema de captación por paneles de tomas sumergidas conectadas a colectores segmentados:
- varias bocas de captación de baja velocidad, separadas espacialmente;
- rejillas y sistemas antiarrastre adaptados a fauna y sedimentos;
- válvulas de aislamiento por ramal;
- instrumentación de presión, caudal, turbidez y diferencial de filtros;
- colectores redundantes y bombas N+1;
- posibilidad de limpiar o aislar una sección sin parar toda la planta;
- toma de emergencia o reserva solo si la evaluación ambiental lo permite.

Un muelle técnico puede alojar pasarelas, puntos de inspección, sensores y conexiones, pero no se debe asumir que un muelle convencional es una toma marina óptima. El diseño debe comparar toma abierta, toma subsuperficial, pozos playeros, galerías filtrantes y emisario/toma compartidos. Las tomas abiertas pueden producir arrastre/impacto de organismos y exposición a algas, oleaje y sedimentos; las subsuperficiales pueden reducir sólidos y ciertos impactos, pero dependen de geología, permeabilidad y caudal.

**No se elimina la conducción principal:** se distribuye la captación y se reduce el fallo único; después los colectores llevan el agua a la estación. La decisión final requiere batimetría, corrientes, oleaje, calidad del agua, sedimentos, biodiversidad, navegación, concesiones y modelización de dispersión de salmuera.

## 8. Autonomía y servicios

La estación puede ser:
- **Grid-connected:** conectada y optimizada con la red.
- **Grid-supporting:** ofrece flexibilidad, reserva o servicios de red.
- **Hybrid islandable:** puede separarse y sostener cargas críticas.
- **Islanded:** aislada de forma permanente, dimensionada para recurso y demanda local.

La autonomía debe expresarse por servicio: horas de electricidad crítica, días de agua potable, días de operación industrial, combustible de respaldo y tiempo de reposición. No se debe declarar «autosuficiente» sin un escenario meteorológico adverso multidiario y un balance anual.

## 9. Productos y límites

Productos potenciales: agua potable/industrial, electricidad, hidrógeno, calor/frío útil, oxígeno acondicionado si existe demanda, salmuera gestionada y materiales recuperados. No se asigna ingreso a subproductos hasta probar calidad, mercado, coste de acondicionamiento y permisos.

## 10. Puertas de desarrollo

- G0: demanda, emplazamiento y recurso definidos.
- G1: balances horarios de 8.760 h y diseño preliminar.
- G2: geotecnia, batimetría, ambiente, red y permisos.
- G3: FEED, CAPEX/OPEX clase apropiada y análisis de riesgos.
- G4: licitación, construcción y puesta en marcha.
- G5: operación con KPI, auditoría energética e hídrica y lecciones aprendidas.

## 11. Estado de evidencia

Este documento es arquitectura conceptual. Las tipologías, tamaños y costes que aparecen en EIR-SCALE y EIR-ECONOMICS son hipótesis para cribado. No son ofertas, proyectos autorizados ni promesas de rendimiento. La viabilidad de cada estación debe demostrarse localmente.
