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
| SCI-01 | Auditoría de afirmaciones | Registro de claims con ID, cita primaria, fecha, unidad, geografía, método y estado | 100% de claims materiales inventariados; críticos verificados, acotados o retirados | Pendiente |
| ENG-01 | Ingeniería del ciclo físico | Memorias reproducibles de energía, agua, H₂, bombeo, almacenamiento y circularidad | Balances con límites de sistema, pérdidas, auxiliares, unidades y escenarios | Pendiente |
| PLANT-01 | 18 fichas de instalaciones | Fichas ampliadas con entradas/salidas, escala, TRL por componente, CAPEX/OPEX, permisos, impactos y fuentes | Ninguna ficha presenta conceptos como proyectos viables sin evidencia | Pendiente |
| FIN-01 | Modelo bottom-up | Datos de proyectos, CAPEX/OPEX anual, financiación, flujos, VAN, TIR, payback y escenarios | Reconciliación de 380.000 M€ o sustitución justificada por cartera realista | Pendiente |
| GIS-01 | Evaluación territorial | SIG reproducible, capas oficiales versionadas, alternativas y restricciones por tecnología | Cada emplazamiento candidato tiene coordenadas, recurso, demanda, agua, red, suelo, riesgos y permisos | Pendiente |
| LEG-01 | Revisión jurídica | Matriz norma/artículo/competencia/procedimiento/autoridad/fecha y observaciones | Cada propuesta institucional y cada familia de instalación tiene ruta jurídica identificada | Pendiente |
| ED-01 | Revisión editorial y bibliografía | Manuscrito revisado, referencias completas, notas, glosario y tablas trazables | Sin contradicciones, duplicidades materiales ni cifras huérfanas | Pendiente |
| PDF-01 | Producción y preflight | Interior y cubierta regenerados desde fuentes, paquete de fuentes y reporte | Fuentes incrustadas, trim/sangrado/lomo/paginación/figuras verificados | Bloqueado por SCI/ENG/ED |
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
