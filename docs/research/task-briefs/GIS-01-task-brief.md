# ESPAÑA 2045 — TASK BRIEF: GIS-01 Territorio y emplazamientos validados

## Objective
Completar la puerta GIS-01 (Territorio e institucional) del plan de validación: definir el protocolo de cribado territorial, cartografiar capas de restricciones y recursos, validar emplazamientos candidatos para las 18 instalaciones del catálogo, y elaborar la matriz de competencias y ruta de permisos por cada propuesta.

## Context
- Rama de trabajo: `research/espana-2045-validation-v1` (no `main`).
- Documentos de referencia: `docs/research/G2-01-PROTOCOLO-HORARIO-8760.md`, `docs/research/SCI-01-CIERRE-PROVISIONAL.md`, `docs/research/CLAIMS_REGISTER.md`, `docs/book/anexos/E-marco-legal.md`, `docs/research/ENG-01-AUDITORIA-INGENIERIA.md`.
- Estado: SCI-01 cerrado (puerta G1). G2 y G3 tienen protocolos definidos pero requieren emplazamientos validados (GIS-01) antes de poder completarse con datos reales.
- Las 18 instalaciones del catálogo (IDS: 01, 02, 03, 04, 05, 06, 08, 10, 12, 17, 23, 24, 26, 28, 29, 31, 33, 36) tienen regiones y nodos portuarios como hipótesis iniciales, no como planes de localización válidos.
- Dependencia previa: G2 necesita coordenadas, potencial de recurso y restricciones de emplazamiento para completar balances horarios.

## Scope
- Definir protocolo de cribado territorial: criterios de exclusión, inclusión y ponderación por tipo de instalación.
- Cartografiar capas de restricciones: Red Natura 2000, hábitats, aves, costas, puertos, ordenación del territorio, urbanismo, patrimonio, zonas de riesgo (inundación, incendios, sequía), infraestructuras (red eléctrica, carreteras, puertos).
- Cartografiar capas de recurso: potencial solar, eólico, hídrico, biomasa, salinidad, profundidad, geología.
- Validar emplazamientos candidatos para las 18 instalaciones: coordenadas, superficie, capacidad técnica, restricciones, alternativas.
- Elaborar matriz de competencias: organismo competente, norma, artículo, procedimiento, plazo, coste, asesoría pendiente por cada familia de instalación.
- Definir ruta de permisos por emplazamiento candidato: evaluación ambiental, autorizaciones de agua, dominio público hidráulico, costas, industria, seguridad, conexión a red.
- No asignar emplazamientos definitivos sin evidencia cartográfica; mantener hipótesis iniciales claramente etiquetadas.
- No realizar análisis legal vinculante (pendiente LEG-01); el protocolo identifica normas relevantes, no las interpreta.

## Non-goals
- No producir mapas definitivos sin datos cartográficos oficiales.
- No asignar coordenadas definitivas sin estudios de impacto ambiental.
- No sustituir la evaluación ambiental ni la autorización administrativa.
- No fusionar a `main` ni publicar sin aprobación explícita.

## Required specialist prompts
- `docs/prompts/00_MASTER_SYSTEM.md` (entrada obligatoria).
- `docs/prompts/08_TERRITORIAL_AND_GIS_ANALYST.md` (método territorial, CRS, incertidumbre).
- `docs/prompts/07_LEGAL_POLICY_AND_GOVERNANCE_REVIEWER.md` (matriz de competencias, normas).
- `docs/prompts/04_FACT_CHECK_AND_CLAIMS_AUDITOR.md` (verificación de claims territoriales).
- `docs/prompts/13_TASK_BRIEF_TEMPLATE.md` (esta ficha).

## Evidence requirements
- Capas cartográficas con fuente, fecha, CRS, escala, limitaciones.
- Cada emplazamiento candidato debe llevar: coordenadas (EPSG:4326 o EPSG:25830), superficie, potencial de recurso, restricciones identificadas, alternativa, estado de validación.
- Cada norma en la matriz de competencias debe llevar: título, artículo, fecha de publicación, vigencia, organismo competente, procedimiento asociado.
- No fabricar coordenadas, capas ni metadatos cartográficos.

## Files and outputs
| Path | Formato | Descripción |
|------|---------|-------------|
| `docs/research/GIS-01-PROTOCOLO-CRIBADO-TERRITORIAL.md` | Markdown | Protocolo de cribado, criterios de exclusión/inclusión, ponderación |
| `docs/research/GIS-01-CAPAS-RESTRICCIONES-RECURSOS.md` | Markdown | Inventario de capas cartográficas necesarias y sus fuentes |
| `docs/research/GIS-01-EMPLACAMIENTOS-CANDIDATOS.md` | Markdown | Emplazamientos por instalación: coordenadas, superficie, restricciones, alternativas |
| `docs/research/GIS-01-MATRIZ-COMPETENCIAS-PERMISOS.md` | Markdown | Matriz de competencias por familia de instalación y ruta de permisos |

## Acceptance criteria
- Protocolo de cribado territorial definido con criterios de exclusión e inclusión por tipo de instalación.
- Inventario de capas cartográficas con fuente, fecha, CRS y limitaciones.
- Cada una de las 18 instalaciones tiene al menos un emplazamiento candidato con coordenadas, superficie, potencial y restricciones identificadas.
- Matriz de competencias por familia de instalación con norma, artículo, organismo, procedimiento, plazo.
- Ruta de permisos definida por emplazamiento candidato.
- Ningún emplazamiento presentado como definitivo sin estudios de impacto ambiental.
- Resultados revisables en PR sin modificaciones no relacionadas.

## Risks and open questions
- No hay datos cartográficos oficiales disponibles en el entorno de trabajo (capas REE/MITECO/EEA no descargadas).
- Las regiones y nodos portuarios del catálogo son hipótesis iniciales, no emplazamientos validados.
- La interacción entre capas de restricción y capas de recurso requiere análisis de superposición (overlay).
- No hay validación jurídica de competencias (pendiente LEG-01).

## Repository constraints
- Rama: `research/espana-2045-validation-v1`; no commitear directamente a `main`.
- Abrir PR draft con resumen y riesgos; no fusionar sin autorización explícita.
- Preservar cambios no relacionados; diffs pequeños y reviewables.

## Final report
- Resumen de hallazgos y decisiones.
- Archivos cambiados y rutas.
- Fuentes utilizadas con URL y fecha de acceso.
- Cálculos realizados y resultados.
- Comandos y tests ejecutados con resultados exactos.
- Limitaciones y bloqueadores documentados.
- Enlace al PR draft.
