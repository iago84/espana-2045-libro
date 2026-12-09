# ESPAÑA 2045 — TASK BRIEF: LEG-01 Revisión jurídica y regulatoria

## Objective
Completar la puerta LEG-01 (Revisión jurídica y regulatoria) del plan de validación: construir la matriz de competencias, identificar normas aplicables por familia de instalación, definir la ruta de permisos y verificar que ninguna propuesta presenta como vigente una norma derogada ni como competencia una potestad inexistente.

## Context
- Rama de trabajo: `gis-01-desarrollo-emplazamientos` (no `main`) — se creará rama dedicada `leg-01-desarrollo-marco-legal` para este trabajo.
- Documentos de referencia: `docs/book/anexos/E-marco-legal.md`, `docs/research/SCI-01-CIERRE-PROVISIONAL.md`, `docs/research/GIS-01-EMPLACAMIENTOS-VALIDADOS.md`, `docs/research/G2-01-PROTOCOLO-HORARIO-8760.md`.
- Estado: SCI-01 cerrado (puerta G1). El anexo E del manuscrito ya identifica normas por área (E.1 a E.9). LEG-01 debe convertirlas en una matriz de competencias operativa por familia de instalación.
- Dependencia previa: GIS-01 parcialmente completo (16 de 18 instalaciones válidas con capas actuales). LEG-01 puede iniciarse en paralelo con GIS-01 desarrollo.

## Scope
- Revisar y completar la matriz de competencias por familia de instalación (18 instalaciones del catálogo).
- Identificar para cada familia: norma aplicable, artículo, organismo competente, procedimiento, plazo estimado, coste, asesoría pendiente.
- Verificar que ninguna norma citada esté derogada y que ninguna competencia se atribuya a una entidad que no la tenga.
- Definir la ruta de permisos por emplazamiento candidato: evaluación ambiental, autorizaciones de agua, costas, industria, seguridad, conexión a red.
- Identificar vacíos legales y requisitos de asesoría externa (abogados, consultores regulatorios).
- No emitir dictamen jurídico vinculante; el resultado es una matriz de identificación de normas y competencias para revisión por profesional del derecho.

## Non-goals
- No sustituir la revisión de un abogado o asesor legal cualificado.
- No autorizar ninguna instalación ni permiso.
- No interpretar normas de forma vinculante.
- No fusionar a `main` ni publicar sin aprobación explícita.

## Required specialist prompts
- `docs/prompts/00_MASTER_SYSTEM.md` (entrada obligatoria).
- `docs/prompts/07_LEGAL_POLICY_AND_GOVERNANCE_REVIEWER.md` (marco legal, competencias, permisos).
- `docs/prompts/13_TASK_BRIEF_TEMPLATE.md` (esta ficha).

## Evidence requirements
- Cada norma debe llevar: título completo, número, fecha de publicación, BOE/EUR-Lex, vigencia, ámbito de aplicación.
- Cada competencia debe llevar: organismo, artículo legal que la atribuye, procedimiento asociado, plazo estimado.
- No fabricar citas, artículos, URLs o metadatos de normas.
- Si una norma no puede verificarse, marcar como "pendiente de verificación".

## Files and outputs
| Path | Formato | Descripción |
|------|---------|-------------|
| `docs/research/LEG-01-TASK-BRIEF.md` | Markdown | Esta ficha |
| `docs/research/LEG-01-MATRIZ-COMPETENCIAS.md` | Markdown | Matriz de competencias por familia de instalación |
| `docs/research/LEG-01-RUTA-PERMISOS.md` | Markdown | Ruta de permisos por tipo de instalación y emplazamiento |
| `docs/research/LEG-01-NORMAS-VERIFICADAS.md` | Markdown | Listado de normas con verificación de vigencia y vigencia |

## Acceptance criteria
- Cada una de las 18 instalaciones tiene asignada al menos una familia jurídica con normas identificadas.
- Matriz de competencias con norma, artículo, organismo, procedimiento, plazo para cada familia.
- Ruta de permisos definida por tipo de instalación (energía, agua, H₂, industria, puerto, acuicultura, etc.).
- Ninguna norma presentada como vigente sin verificación de BOE/EUR-Lex.
- Ninguna competencia atribuida a entidad sin base legal identificada.
- Vacíos legales y requisitos de asesoría externa documentados.
- Resultados revisables en PR sin modificaciones no relacionadas.

## Risks and open questions
- Algunas normas autonómicas (CCAA) no están identificadas en el anexo E (solo estatales y europeas).
- La vigencia de algunas normas puede haber cambiado desde la última actualización del anexo.
- La competencia sobre ciertos ámbitos (costas, puertos, aguas) puede estar compartida entre administración estatal y autonómica.
- No hay revisión jurídica externa todavía (pendiente EXT-01).

## Repository constraints
- Rama: crear rama dedicada `leg-01-desarrollo-marco-legal` desde `main`; no commitear directamente a `main`.
- Abrir PR draft con resumen y riesgos; no fusionar sin autorización explícita.
- Preservar cambios no relacionados; diffs pequeños y reviewables.

## Final report
- Resumen de hallazgos y decisiones.
- Archivos cambiados y rutas.
- Normas verificadas con URL y fecha de acceso.
- Vacíos legales y requisitos de asesoría externa.
- Enlace al PR draft.
