# Plan de validación integral — ESPAÑA 2045

**Rama:** `research/espana-2045-validation-v1`  
**Base:** `main` en `05189b1c34f49568c18fea35ca00a6ed61ec3bd3`  
**Estado:** en ejecución. Este plan no certifica el contenido ni autoriza publicación.  
**Objetivo:** convertir el borrador editorial consolidado en un documento verificable, reproducible y defendible, o retirar/modificar las propuestas que no superen la evidencia.

## Estado inicial comprobado

- La compilación editorial contiene 30 entradas distribuidas en 6 partes; la Parte VI contiene seis anexos.
- Existen 18 fichas técnicas conceptuales. El inventario las marca expresamente como no auditadas y con madurez pendiente de validación.
- El registro de afirmaciones contiene cifras verificadas, corregidas y pendientes, pero aún no demuestra cobertura del 100% de las afirmaciones materiales del manuscrito.
- El modelo financiero transcribe 380.000 M€ en seis ejes, pero no dispone de cartera de proyectos, calendario anual, base de precios, OPEX, flujos de caja, VAN/TIR ni sensibilidad.
- La revisión territorial es un método de cribado. No hay 18 emplazamientos validados ni due diligence parcelaria.
- La revisión jurídica es un cribado inicial, no una matriz exhaustiva de competencias, permisos y artículos aplicables.
- El PDF interior y la cubierta heredados pasan controles estructurales, pero no están aprobados para imprenta: fuentes no incrustadas, balance de bombeo antiguo en el interior y lomo/cubierta sin reconciliar con la paginación final.
- CI de `main` pasó en el commit base. La rama de investigación debe ejecutar su propio workflow tras las correcciones de rutas y disparadores.

## Paquetes de trabajo

| ID | Paquete | Entregable verificable | Criterio de cierre | Estado |
|---|---|---|---|---|
| GOV-01 | Gobierno y estructura | Índice/roadmap/manifiestos sincronizados; registro de decisiones | No quedan referencias a PR/ramas antiguas ni fuentes canónicas ambiguas | En curso |
| SCI-01 | Auditoría de afirmaciones | Registro de claims con ID, cita primaria, fecha, unidad, geografía, método y estado | 100% de claims materiales inventariados; críticos verificados, acotados o retirados | En curso — primera pasada documentada |
| ENG-01 | Ingeniería del ciclo físico | Memorias reproducibles de energía, agua, H₂, bombeo, almacenamiento y circularidad | Balances con límites de sistema, pérdidas, auxiliares, unidades y escenarios | En curso — revisión de coherencia y balances base |
| PLANT-01 | 18 fichas de instalaciones | Fichas ampliadas con entradas/salidas, escala, TRL por componente, CAPEX/OPEX, permisos, impactos y fuentes | Ninguna ficha presenta conceptos como proyectos viables sin evidencia | En curso — auditoría estructural de las 18 fichas; ampliación técnica pendiente |
| FIN-01 | Modelo bottom-up | Datos de proyectos, CAPEX/OPEX anual, financiación, flujos, VAN, TIR, payback y escenarios | Reconciliación de 380.000 M€ o sustitución justificada por cartera realista | En curso — reconciliación aritmética; modelo bottom-up pendiente |
| GIS-01 | Evaluación territorial | SIG reproducible, capas oficiales versionadas, alternativas y restricciones por tecnología | Cada emplazamiento candidato tiene coordenadas, recurso, demanda, agua, red, suelo, riesgos y permisos | En curso — protocolo de cribado; sin emplazamientos validados |
| LEG-01 | Revisión jurídica | Matriz norma/artículo/competencia/procedimiento/autoridad/fecha y observaciones | Cada propuesta institucional y cada familia de instalación tiene ruta jurídica identificada | En curso — matriz de familias; revisión exhaustiva pendiente |
| ED-01 | Revisión editorial y bibliografía | Manuscrito revisado, referencias completas, notas, glosario y tablas trazables | Sin contradicciones, duplicidades materiales ni cifras huérfanas | En curso — auditoría inicial; cotejo línea a línea pendiente |
| PDF-01 | Producción y preflight | Interior y cubierta regenerados desde fuentes, paquete de fuentes y reporte | Fuentes incrustadas, trim/sangrado/lomo/paginación/figuras verificados | Bloqueado — preflight heredado no apto para imprenta |
| EXT-01 | Revisión externa | Informes independientes y matriz de respuesta | Observaciones críticas resueltas o declaradas como limitaciones | Pendiente |

## Orden de ejecución

1. **Cerrar GOV-01:** reparar validadores y CI tras archivar documentos, actualizar roadmap, README y registro de decisiones.
2. **SCI-01:** dividir el registro de claims en lotes temáticos; priorizar afirmaciones críticas que condicionan otras cifras.
3. **ENG-01 y PLANT-01:** empezar por agua, electrólisis/H₂, bombeo y almacenamiento; después las instalaciones restantes. Recalcular y distinguir potencial teórico, capacidad técnica y producción efectiva.
4. **FIN-01:** fijar euros constantes de 2026, inflación de conversión, calendario anual, coste de capital, vida útil y contrafactual antes de calcular VAN/TIR.
5. **GIS-01:** construir cribado nacional y luego alternativas por instalación; no asignar ubicaciones definitivas sin datos parcelarios.
6. **LEG-01:** revisar primero Fundación/Fondo, competencias estatales-autonómicas-locales, ayudas de Estado, contratación, agua, energía y evaluación ambiental.
7. **ED-01:** integrar resultados y retirar afirmaciones que no superen evidencia.
8. **PDF-01 y EXT-01:** solo después de congelar el texto español revisado.

## Puertas de calidad

- **G0 — Repositorio reproducible:** build, validador, aritmética, tests y CI pasan desde esta rama.
- **G1 — Evidencia:** claims materiales trazados y clasificados.
- **G2 — Ingeniería:** balances y madurez contrastados independientemente.
- **G3 — Economía:** CAPEX/OPEX y flujos reproducibles; VAN/TIR por escenario.
- **G4 — Territorio y derecho:** alternativas condicionadas y permisos/competencias documentados.
- **G5 — Edición:** manuscrito y anexos sin contradicciones críticas.
- **G6 — Publicación:** revisión externa, derechos, metadatos y preflight de imprenta aprobados.

No se avanzará una puerta por el mero hecho de que existan archivos o tests estructurales. Las puertas G1–G6 requieren evidencia sustantiva.

## Decisiones abiertas

1. Determinar si el presupuesto de 380.000 M€ es una hipótesis política, una envolvente de inversión o una cartera de proyectos; no confundir estas categorías.
2. Definir qué significa «retorno» en cada eje: financiero, fiscal, socioeconómico o macroeconómico.
3. Decidir qué tecnologías se mantienen como conceptos de investigación y cuáles tienen casos demostrables en España.
4. Determinar si la Parte VI forma parte del cuerpo editorial o se presenta como apéndices.
5. Confirmar los metadatos finales de autoría, sello e ISBN antes de producción.

## Política de rama

- Todo el trabajo de esta fase se realiza en esta rama.
- `main` permanece estable.
- No se fusiona ni publica sin aprobación expresa.
- Los datos de fuentes se conservan con fecha de descarga, URL, licencia, unidad, ámbito y versión.
- Las hipótesis que no puedan demostrarse no se disfrazan de hechos: se acotan, se marcan o se retiran.


## Entregables de la primera pasada (8-12-2026)

- [SCI-01 — Auditoría de afirmaciones](SCI_01_CLAIMS_AUDIT.md)
- [ENG-01 — Balances físicos](ENG_01_PHYSICAL_BALANCES.md)
- [PLANT-01 — Auditoría de las 18 fichas](PLANT_01_18_INSTALLATIONS_AUDIT.md)
- [FIN-01 — Reconciliación financiera](FIN_01_FINANCIAL_MODEL_RECONCILIATION.md)
- [GIS-01 — Cribado territorial](GIS_01_TERRITORIAL_SCREENING.md)
- [LEG-01 — Matriz jurídica](LEG_01_LEGAL_COMPETENCE_MATRIX.md)
- [ED-01 — Auditoría editorial](ED_01_EDITORIAL_AUDIT.md)
- [PDF-01 — Bloqueos de imprenta](PDF_01_PRODUCTION_BLOCKERS.md)

**Estado real:** se han creado los ocho informes iniciales y actualizado el registro de claims y el índice de instalaciones. Ningún paquete sustantivo se considera cerrado: faltan verificaciones individuales, datos de proyecto, GIS ejecutado, dictamen jurídico, edición completa y producción PDF final.


## Bases de diseño cuantificadas — primera tanda

- [01A Electrólisis 100 MW](PLANT_01_DESIGN_BASIS_ELECTROLYSIS.md)
- [01B Desalación SWRO 20.000 m³/d](PLANT_01_DESIGN_BASIS_DESALINATION.md)
- [01C Microred BESS 20 MW / 80 MWh útiles](PLANT_01_DESIGN_BASIS_MICROGRID.md)
- [01D Suministro portuario H₂ 2 t/d](PLANT_01_DESIGN_BASIS_H2_LOGISTICS.md)
- [01E Almacenamiento tampón H₂ 10 t útiles](PLANT_01_DESIGN_BASIS_H2_BUFFER.md)
- [01F Bombeo reversible 50.000 m³ / 200 m](PLANT_01_DESIGN_BASIS_PUMPED_HYDRO.md)

Estas bases son escenarios de prefactibilidad y no constituyen CAPEX validado, emplazamientos ni proyectos autorizados.


## Integración de sistema — SYS-01

- [SYS-01 — Balance integrado Agua–Solar–Hidrógeno–Bombeo](SYS_01_INTEGRATED_WATER_SOLAR_HYDROGEN_PUMPED_STORAGE.md)

Primera conclusión de compatibilidad: las bases nominales de electrólisis (11.538 t H₂/año), expedición (660 t/año), buffer (10 t) y desalación (6,935 hm³/año) no están equilibradas entre sí. El informe cuantifica los desajustes, fija la frontera de balance y especifica el protocolo de modelización horaria. No contiene aún perfiles meteorológicos reales ni un despacho horario validado.


## Programa EIR — Estaciones Intermodales de Recursos (8-12-2026)

Se abre una línea de ingeniería conceptual transversal para integrar agua, energía, hidrógeno, almacenamiento, captación distribuida y logística:
- [EIR-00 — Concepto maestro](EIR_00_CONCEPT_MASTER.md)
- [EIR-ARCH — Arquitectura, muelles y crecimiento vertical](EIR_01_ARCHITECTURE.md)
- [EIR-FLOW — Diagramas y balances](EIR_02_FLOW_BALANCES.md)
- [EIR-SCALE — Tipologías y escalado](EIR_03_SCALE_CATALOGUE.md)
- [EIR-AUTONOMY — Microred y resiliencia](EIR_04_AUTONOMY_MICROGRID.md)
- [EIR-ECONOMICS — CAPEX y cartera preliminar](EIR_05_ECONOMICS_PORTFOLIO.md)
- [EIR-DECISIONS — Decisiones y riesgos](EIR_06_DECISIONS_AND_RISKS.md)
- Modelo reproducible: `technical/finance/eir_portfolio_scenarios.json` y `scripts/eir_portfolio_model.py`; test: `tests/test_eir_portfolio_model.py`.

**Resultado inicial:** se han definido cuatro escalas S/M/I/X, arquitectura por bandas, estadio-cisterna compartimentado, captación marina multirramal como alternativa a comparar, microred con cargas prioritarias y escenarios del 1/5/10% de la envolvente 380.000 M€. El conteo de conjuntos no incluye generación renovable, refuerzos de red ni OPEX; por tanto no equivale a estaciones autónomas financiables.

**Estado:** concepto 0.1. Pendiente de validación hidráulica marina, geotecnia/estructura, modelo horario 8.760 h, evaluación ambiental, ingeniería de seguridad, cotizaciones EPC, GIS y demanda/ofertas de compra. No avanzar a FEED ni asignar ubicaciones sin superar las puertas G0–G3.


## EIR-01 — Ingeniería conceptual FEED (8-12-2026)

Se han añadido tres paquetes de ingeniería y herramientas reproducibles:
- [EIR-01A — Captación marina e hidráulica](EIR_07_FEED_HYDRAULICS.md): caudales, ramales distribuidos, N+1, Darcy–Weisbach, pérdidas y potencia de bombeo.
- [EIR-01B — Secciones y crecimiento vertical](EIR_08_STRUCTURAL_SECTIONS.md): secciones funcionales, tipología de cisternas, cargas hidrostáticas y reservas de ampliación.
- [EIR-01C — Modelo horario 8.760 h](EIR_09_HOURLY_MODEL.md): despacho heurístico de renovables, RO, BESS, agua e hidrógeno.

Herramientas:
- `scripts/eir_hydraulic_screen.py`
- `scripts/eir_structural_screen.py`
- `scripts/eir_hourly_simulator.py`
- Datos de referencia: `technical/engineering/eir_hydraulic_reference.json`, `technical/engineering/eir_structural_reference.json`
- Tests: `tests/test_eir_feed_models.py`

**Límite de madurez:** el simulador utiliza perfiles sintéticos deterministas salvo que se proporcione CSV horario real. No es pronóstico ni optimización económica. El cálculo hidráulico no resuelve NPSH, transitorios, oleaje o ecología marina. El cálculo estructural solo obtiene masa y presión hidrostática; no dimensiona hormigón, acero ni cimentación. Por tanto, EIR-01 está en etapa de ingeniería conceptual de cribado, no es un FEED contractual o apto para construcción.

**Siguiente puerta:** sustituir perfiles sintéticos por datos meteorológicos y demanda de un emplazamiento candidato; validar curvas de bombas/electrolizador/BESS; completar NPSH y golpe de ariete; encargar geotecnia y anteproyecto estructural; comparar alternativas de captación y salmuera; y obtener revisión independiente.


## Consolidación EIR y transferencia a implementación (8-12-2026)

La decisión de programa es desarrollar primero una EIR-I demostradora y comparar tres arquetipos (costero, interior e industrial), no replicar cien plantas idénticas. La memoria completa de decisiones, cálculos, limitaciones y backlog está en [EIR-10](EIR_10_HISTORY_DECISIONS_AND_BACKLOG.md); el programa de demostración y estrategia empresarial en [EIR-11](EIR_11_DEMONSTRATOR_AND_BUSINESS_CASE.md).

La aplicación local-first se especifica en [EIR Simulator Product Spec](EIR_SIMULATOR_PRODUCT_SPEC.md), con esquema en [EIR_SIMULATOR_DATA_SCHEMA](EIR_SIMULATOR_DATA_SCHEMA.md), prompts de implementación en [Prompt Pack](PROMPT_PACK_EIR_TRae_KILOCODE.md) y handoff en [EIR-12](EIR_12_IMPLEMENTATION_HANDOFF.md).

**Prioridad inmediata:** corregir el motor horario existente antes de construir la interfaz. Se ha identificado que el modelo puede contabilizar producción RO durante horas en las que las cargas fijas no reciben toda la energía solicitada. Deben añadirse balances horarios, validación de CSV y tests de conservación. No usar la simulación actual como evidencia de viabilidad.

**CI:** run 48137256982 en HEAD 6d85703a7a27128cf31b3e6a38f454b86f683e00 completado con éxito, incluido preflight PDF. Esto valida workflow y checks automatizados, no la ingeniería física ni la economía de EIR.
