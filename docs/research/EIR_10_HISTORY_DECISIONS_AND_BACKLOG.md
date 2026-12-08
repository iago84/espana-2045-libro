# EIR-10 — Memoria consolidada, decisiones y backlog

**Programa:** ESPAÑA 2045 · Estaciones Intermodales de Recursos (EIR)  
**Versión:** 1.0 · **Fecha:** 2026-12-08  
**Estado:** memoria de trabajo consolidada; concepto y modelos preliminares, no ingeniería de detalle.

## 1. Propósito y alcance

Esta memoria reúne la visión, los conceptos, cálculos, decisiones y tareas EIR desarrollados hasta el 8-12-2026. Se crea como punto de transferencia para continuar el trabajo con TRAE y KiloCode. No sustituye las fuentes técnicas enlazadas ni convierte hipótesis en hechos.

La EIR se concibe como una plataforma modular de captación, tratamiento, conversión, almacenamiento y distribución de recursos locales: agua, electricidad, hidrógeno y calor, con gestión de subproductos y una capa de control común. La estrategia aprobada es desarrollar primero una EIR-I demostradora y comparar tres configuraciones geográficas, no replicar cien estaciones idénticas.

## 2. Evolución de la idea y decisiones acordadas

### 2.1 Visión física y arquitectónica
- Arquitectura modular con módulos intercambiables, secciones funcionales, cimentaciones y previsión de ampliación.
- El concepto estadio-cisterna es un núcleo arquitectónico de servicios y espacio público/industrial, no una gran piscina bajo un edificio ocupado. Los depósitos deben ser unidades separadas, sectorizadas, inspeccionables y calculadas estructuralmente.
- Los depósitos cúbicos C-100, C-250, C-500 y C-1K son geometrías de referencia bruta; el volumen útil debe descontar resguardo, sedimentos, accesos y volumen no bombeable.
- Se favorece crecimiento vertical de procesos ligeros, salas, galerías, control y cubiertas; no apilar grandes masas de agua sin cálculo específico.
- BESS, transformadores, compresión y almacenamiento de H₂ se sitúan en recintos separados según normativa y análisis de riesgos, conectados por galerías técnicas donde proceda.
- El diseño debe reservar espacio, pasillos, interfaces, conexiones y capacidad de cimentación para futuras fases.

### 2.2 Captación marina
Se propuso sustituir la dependencia de una única gran toma por paneles de captación distribuidos en muelles técnicos o estructuras marinas, conectados mediante ramales aislables y colectores. Objetivos: redundancia, mantenimiento por sectores y reducción del fallo único.

Decisión técnica: la distribución no elimina la conducción troncal; divide la toma y puede reducir la vulnerabilidad. Se deben comparar toma abierta, pozos playeros, galerías filtrantes y sistemas mixtos. No se dará por hecho que un muelle convencional sea una ubicación apta. Se requieren batimetría, oleaje, corrientes, calidad, sedimentos, biodiversidad, navegación, concesiones y evaluación de dispersión de salmuera.

### 2.3 Energía y autonomía
- Microred híbrida con conexión a red, capacidad de isla y servicios críticos definidos.
- Autonomía expresada por servicio y duración; no usar «autosuficiente» sin balance anual y escenario adverso multidiario.
- BESS debe evaluarse por MW, MWh útiles, duración, eficiencia, degradación, disponibilidad y estrategia de reserva.
- Bombeo reversible solo si topografía, geología, agua, permisos y coste lo justifican.
- EMS/SCADA con control jerárquico, protecciones, medición, ciberseguridad, registro de eventos y operación degradada segura.

### 2.4 Agua, H₂ y productos
- No instalar desalación por defecto: en interior priorizar reutilización, lluvia, almacenamiento y fuentes sostenibles.
- No instalar electrólisis sin demanda, acceso eléctrico, agua, compresión, almacenamiento, logística y contratos.
- El oxígeno solo se monetiza si se prueba pureza, acondicionamiento, demanda y coste logístico.
- La salmuera y demás residuos requieren gestión ambiental; no son ingresos por defecto.

### 2.5 Estrategia de desarrollo aprobada
1. EIR-I demostradora modular.
2. Comparar EIR costera, EIR interior y EIR industrial.
3. Identificar módulos universales y módulos dependientes de geografía/demanda.
4. Validar en simulador antes de congelar diseño físico.
5. Escalar por módulos y cartera de emplazamientos, no por una cifra arbitraria de estaciones.

## 3. Línea base cuantitativa heredada

Los siguientes datos proceden de escenarios de prefactibilidad del programa y deben conservar sus límites:

| Subsistema de referencia | Base de cálculo | Resultado preliminar |
|---|---:|---:|
| Electrólisis | 100 MW × 6.000 h/año; 52 kWh/kg | 11.538 t H₂/año |
| Agua de electrólisis | 17–22 L/kg H₂ de proceso | 196.154–253.846 m³/año |
| SWRO | 20.000 m³/d; 95% disponibilidad | 6,935 hm³/año |
| SWRO energía | 3,5–4,9 kWh/m³ | 24,27–34,0 GWh/año |
| Logística H₂ | 2 t/d × 330 d | 660 t/año |
| Buffer H₂ | 10 t × 33,33 kWh/kg LHV | 333,3 MWh LHV |
| BESS | 20 MW / 80 MWh útiles; RTE 85% | 4 h nominales; 94,1 MWh carga por 80 MWh salida |
| Bombeo | 50.000 m³; 200 m; η turbina-generador 78% | 27,25 MWh potenciales; 21,26 MWh generación bruta |

Desajustes detectados:
- La producción de agua SWRO es aproximadamente 27–35 veces el agua de proceso requerida por el electrolizador de 100 MW, antes de otras demandas.
- La expedición logística de 660 t/año equivale a solo 5,7% de la producción nominal anual de H₂.
- Un buffer de 10 t equivale a unas 7,6 horas de producción media del electrolizador, pero a cinco días de expedición a 2 t/d.
- El BESS de 4 h no resuelve déficits renovables multidiarios.
- El rendimiento de turbina-generador del 78% no es eficiencia round-trip del ciclo de bombeo.
- El consumo eléctrico conocido del conjunto inicial se estimó en 625,85–635,58 GWh/año, con límites explícitos y sin auxiliares completos. No usarlo como balance final.

Estos desajustes hacen necesario redimensionar subsistemas según demanda real; no son defectos que deban ocultarse.

## 4. Artefactos creados

### Concepto y arquitectura
- `EIR_00_CONCEPT_MASTER.md`: propósito, módulos, campus, depósitos, crecimiento vertical, captación distribuida y puertas de desarrollo.
- `EIR_01_ARCHITECTURE.md`: bandas funcionales, alternativas de captación, estadio-cisterna y secciones.
- `EIR_02_FLOW_BALANCES.md`: balances preliminares de agua, energía, H₂, calor y salmuera.
- `EIR_03_SCALE_CATALOGUE.md`: tipologías S/M/I/X y escalado.
- `EIR_04_AUTONOMY_MICROGRID.md`: microred, EMS, isla y emergencias.
- `EIR_05_ECONOMICS_PORTFOLIO.md`: hipótesis de CAPEX y escenarios de cartera.
- `EIR_06_DECISIONS_AND_RISKS.md`: decisiones, riesgos y estudios.

### Ingeniería conceptual FEED
- `EIR_07_FEED_HYDRAULICS.md`: captación marina, caudales, ramales, N-1 y pérdidas.
- `EIR_08_STRUCTURAL_SECTIONS.md`: secciones, masas de agua, presión hidrostática y crecimiento.
- `EIR_09_HOURLY_MODEL.md`: arquitectura de simulación 8.760 h.
- `technical/engineering/eir_hydraulic_reference.json`
- `technical/engineering/eir_structural_reference.json`
- `scripts/eir_hydraulic_screen.py`
- `scripts/eir_structural_screen.py`
- `scripts/eir_hourly_simulator.py`
- `scripts/eir_portfolio_model.py`
- `technical/finance/eir_portfolio_scenarios.json`
- Tests EIR en `tests/test_eir_*.py`.

### Limitaciones de lo hecho
- Son modelos de cribado transparentes, no CFD, diseño estructural firmado, simulación dinámica de proceso ni FEED de contratista.
- El perfil horario sintético no es meteorología real de un lugar.
- No existen parcelas/municipios validados ni permisos concedidos.
- CAPEX/OPEX son allowances preliminares, no ofertas EPC ni coste total de propiedad validado.
- No hay todavía gemelo digital conectado a equipos ni datos SCADA.
- La simulación actual requiere revisión de conservación de masa y energía antes de usarse como referencia de inversión.

## 5. Hallazgos de revisión del simulador actual

Archivo: `scripts/eir_hourly_simulator.py`.

Se detecta un riesgo de modelización que debe corregirse antes de usarlo para decisiones:
- El código calcula déficit eléctrico no servido cuando la red y batería no cubren cargas fijas, pero aun así calcula producción de agua a partir de `ro_power`. En una hora con déficit, el RO podría figurar produciendo aunque no se haya suministrado su energía. La producción debe condicionarse a la potencia efectivamente alimentada y a las prioridades de carga.
- Validar que los inventarios nunca superan capacidad, que los caudales/producciones no son negativos y que se conserva el balance de cada vector.
- Definir explícitamente cuándo se satisface la demanda desde inventario, cuándo se produce para reponerlo y cómo se contabilizan pérdidas, purgas, consumos auxiliares y degradación.
- Validar parámetros y CSV: unidades, NaN, rangos, 8.760 filas, orden/duplicados horarios, disponibilidad de red binaria y valores no negativos.
- Añadir balance energético horario y anual: renovable + red + descarga = cargas + electrólisis + carga batería + vertido + pérdidas, con convención inequívoca de signos.
- La eficiencia RTE se reparte simétricamente con raíz cuadrada; es una simplificación que debe ser configurable y permitir eficiencias de carga/descarga separadas.
- Añadir trazas horarias exportables, métricas de horas no servidas, agua/H₂ no suministrados, SOC, curtailment y coste.

No presentar la versión actual como validada. Mantener el código histórico y crear tests/regresión antes de cambiar la lógica.

## 6. Tres configuraciones a estudiar

### A. EIR costera
- Captación marina distribuida, pretratamiento, SWRO opcional/modular y gestión de salmuera.
- Agua potable/industrial, renovables, BESS y posible H₂.
- Debe comparar toma abierta distribuida con pozos playeros/galerías filtrantes.
- Variables críticas: oleaje, corrosión, biofouling, sedimentos, calidad, biodiversidad, concesiones, emisario, demanda y conexión eléctrica.

### B. EIR interior
- Sin desalación en la configuración base.
- Agua regenerada, pluviales, almacenamiento y tratamiento según calidad y uso.
- Renovables, BESS y eventualmente bombeo donde haya topografía.
- H₂ solo si hay demanda local y cadena logística demostrable.
- Variables críticas: derechos de agua, disponibilidad estacional, calidad, sequía, almacenamiento, conexión, usos del suelo y permisos.

### C. EIR industrial
- Centro de suministro de electricidad, H₂, calor/frío y posiblemente agua de proceso.
- Electrólisis modular ligada a contratos de suministro y demanda firme.
- Compresión/almacenamiento dimensionados por perfil de cliente y logística.
- BESS para flexibilidad y continuidad; red como soporte salvo caso insular justificado.
- Variables críticas: offtake, pureza/presión, simultaneidad, precio eléctrico, factor de utilización, seguridad industrial y contratos.

## 7. Arquitectura de la aplicación EIR Simulator

La aplicación será un banco de ingeniería y economía, no un configurador de promesas comerciales.

### Capas
1. UI web interactiva.
2. API de escenarios y cálculos.
3. Motor de simulación determinista y versionado.
4. Catálogo de módulos con parámetros, unidades, rangos y fuentes.
5. Persistencia de escenarios y versiones.
6. Exportación de informes y series horarias.
7. Capa de incertidumbre/sensibilidad.
8. Registro de auditoría de entradas y cambios.

### Módulos funcionales
- Captación y fuente de agua.
- Tratamiento, RO/reutilización y calidad.
- Depósitos y balance hídrico.
- Generación renovable y red.
- Transformación, microred y cargas.
- BESS y bombeo.
- Electrólisis, compresión, buffer y expedición H₂.
- Calor, recuperación y subproductos.
- EMS, isla y emergencias.
- CAPEX, OPEX, ingresos, deuda, impuestos, VAN/TIR, LCOE/LCOW/LCOH y sensibilidad.
- Comparador costera/interior/industrial.
- Escenarios 8.760 h y exportación.

### Principios de producto
- Unidades visibles en cada control.
- Hipótesis distinguibles de datos medidos.
- Rango mínimo/base/máximo y fuente de cada parámetro.
- No calcular TIR si los flujos no están completos.
- No asumir ingresos por agua/H₂/oxígeno/calor sin contrato o precio explícito.
- Mostrar errores de balance y no solo KPI.
- Guardar escenarios con versión del motor, configuración y fecha.
- Modo demostración con perfiles sintéticos claramente etiquetados.

## 8. Economía y oportunidad empresarial

La oportunidad comercial no es necesariamente construir y poseer todas las plantas. Evaluar por separado:
1. Ingeniería conceptual/FEED y estudios de viabilidad.
2. Integración de módulos y gestión EPC con socios cualificados.
3. Desarrollo/promoción de proyectos y permisos.
4. Operación y mantenimiento (O&M).
5. Software EMS, monitorización y gemelo digital como servicio.
6. Venta de módulos/paquetes repetibles y mantenimiento.
7. Propiedad de activos y venta de agua/energía/H₂, que requiere capital y riesgo mucho mayores.

Estrategia prudente: empezar como desarrollador de ingeniería y software, seleccionar un caso de uso pequeño con cliente ancla, obtener datos y cartas de interés, asociarse con ingenierías/operadores autorizados y solo después estudiar SPV/propiedad de activos. No financiar una planta especulativa con ingresos supuestos.

## 9. Backlog priorizado

| Prioridad | ID | Trabajo | Resultado exigido |
|---|---|---|---|
| P0 | SIM-01 | Corregir motor horario y balances | Tests de conservación, inventarios, límites y cortes de red |
| P0 | SIM-02 | Esquema de módulos y unidades | Catálogo versionado con fuente, unidad, rango y madurez |
| P0 | SIM-03 | MVP UI | Configurador, KPIs, gráficas, alarmas y exportación |
| P0 | DEM-01 | Caso EIR-I de referencia | Demandas, límites y servicios críticos definidos |
| P1 | EIR-CST | Configuración costera | Captación, SWRO, salmuera, costa y permisos |
| P1 | EIR-INL | Configuración interior | Reutilización, lluvia, agua recuperada y sequía |
| P1 | EIR-IND | Configuración industrial | Ofertas, offtake, H₂, energía y calor |
| P1 | ECO-01 | Modelo económico por proyecto | CAPEX/OPEX, cash flow, VAN/TIR y escenarios |
| P1 | DATA-01 | Datos reales | Meteo, demanda, agua, precios y red por ubicación |
| P2 | GIS-01 | Cribado geográfico | Shortlist con restricciones, sin declarar parcelas viables |
| P2 | SAF-01 | Seguridad y permisos | HAZID/HAZOP preliminar, ATEX, Seveso cuando aplique, agua, costa y ambiente |
| P2 | PILOT-01 | Plan de piloto | Pruebas FAT/SAT, commissioning y KPI de operación |
| P3 | SCALE-01 | Modelo de cartera | Replicabilidad, cadena de suministro y financiación |

## 10. Criterios de aceptación de EIR-I

EIR-I no se considera validada hasta:
- Tener una demanda y emplazamiento candidato explícitos, o un caso abstracto con supuestos publicados.
- Cerrar balances anuales y horarios de agua, electricidad, H₂ y calor.
- Demostrar operación conectada, isla y recuperación ante fallo.
- Verificar capacidad de almacenamiento y autonomía por servicio.
- Presentar CAPEX/OPEX y sensibilidad con cotizaciones o referencias trazables.
- Completar evaluación preliminar ambiental, de seguridad, red y permisos.
- Revisar independientemente los modelos y resultados.
- Comparar las tres familias y justificar qué módulos se conservan.

## 11. Reglas para TRAE/KiloCode

- Trabajar únicamente en `research/espana-2045-validation-v1`.
- Inspeccionar estado real antes de editar; no asumir que este documento sustituye al código.
- No modificar ni fusionar `main`.
- No borrar artefactos históricos; cambios del motor con tests de regresión.
- No inventar APIs, datos de fabricantes, permisos, precios, ubicaciones ni cotizaciones.
- No declarar validación física/financiera a partir de tests de software.
- Entregar commits pequeños, logs de tests, archivos modificados y limitaciones.
- No desplegar ni publicar sin autorización.
