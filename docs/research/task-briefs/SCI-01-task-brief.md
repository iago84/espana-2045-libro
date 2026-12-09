# ESPAÑA 2045 — TASK BRIEF: SCI-01 Auditoría de afirmaciones materiales

## Objective
Completar el inventario semántico de todas las afirmaciones materiales cuantitativas y técnicas del manuscrito ESPAÑA 2045 (30 secciones, 6 partes, 18 fichas de instalaciones), asignando ID estable, verificando contra fuentes primarias, calculando independientemente los balances y clasificando por severidad. Cierre del paquete SCI-01 del plan de validación (puerta G1: evidencia).

## Context
- Rama de trabajo: `research/espana-2045-validation-v1` (no `main`).
- Documentos de referencia: `technical/reviews/CLAIMS_REGISTER.md`, `docs/research/SCI_01_CLAIMS_AUDIT.md`, `docs/audit/INITIAL_FACT_CHECK_2026-12.md`, `docs/research/VALIDATION_PLAN.md`.
- Estado actual: primera pasada documental del 8-12-2026; SCI-01 declarado "No cerrado". Falta inventario semántico completo de ~767 apariciones numéricas detectadas en el manuscrito compilado.
- Prioridad P0: energía, agua, H₂, bombeo, almacenamiento, inversión, deuda. Prioridad P1: demografía, productividad, I+D, dependencia energética, ferrocarril, agua/desertificación.

## Scope
- Leer íntegramente las 30 secciones del manifiesto (`docs/book/sections_manifest.json`) y las 18 fichas técnicas del catálogo.
- Extraer cada afirmación cuantitativa o técnica como claim atómico con ID estable (`SCI-XXX`).
- Verificar cada claim contra fuente primaria (INE, Banco de España, Eurostat, MITECO, REE, OTLE, UE, etc.) con fecha, unidad, geografía, método y definición.
- Recalcular independientemente los balances energéticos y materiales (ej. 100 MWh, bombeo, electrólisis, desalación).
- Clasificar severidad: Critical / High / Medium / Low.
- Actualizar `CLAIMS_REGISTER.md` con estados `pendiente`, `en_revision`, `verificada`, `corregida`, `retirada`.
- Actualizar `SCI_01_CLAIMS_AUDIT.md` con resultados, tratamientos editoriales y decisiones.
- Proponer correcciones de texto en el manuscrito donde un claim esté sin fuente, obsoleto, ambiguo o contradictorio.
- No reescribir la tesis del autor sin explicación; mantener alternativas contenciosas visibles.

## Non-goals
- No certificar contenido científico, técnico, legal o financiero.
- No autorizar publicación ni marcar el libro como listo.
- No hacer revisión externa (paquete EXT-01).
- No sustituir una cifra por otra sin conservar fuente, fecha, unidad, definición y método.
- No fusionar a `main` ni publicar sin aprobación explícita.

## Required specialist prompts
- `docs/prompts/00_MASTER_SYSTEM.md` (entrada obligatoria).
- `docs/prompts/04_FACT_CHECK_AND_CLAIMS_AUDITOR.md` (procedimiento y severidad).
- `docs/prompts/05_TECHNICAL_ENGINEERING_REVIEWER.md` (para secciones de energía, agua, H₂, bombeo, almacenamiento).
- `docs/prompts/06_ECONOMIC_AND_FINANCIAL_REVIEWER.md` (para claims de inversión, deuda, ROI, multiplicador).
- `docs/prompts/13_TASK_BRIEF_TEMPLATE.md` (esta ficha).

## Evidence requirements
- Fuente primaria preferente: legislación, boletines oficiales, agencias estadísticas, reguladores, ministerios, instituciones UE, operadores de sistema, organismos públicos de investigación.
- Registrar: editor/autor, título, fecha de publicación, URL o DOI persistente, fecha de acceso, cobertura geográfica y temporal, unidad, limitaciones.
- Distinguir fecha de publicación del periodo de referencia del dato.
- No fabricar citas, páginas, citas textuales, enlaces ni metadatos de fuentes.
- Si la evidencia es débil o conflictiva, declararlo y conservar la incertidumbre.

## Files and outputs
| Path | Formato | Descripción |
|------|---------|-------------|
| `technical/reviews/CLAIMS_REGISTER.md` | Markdown | Registro ampliado con todos los claims materiales, ID, evidencia, fuente primaria, estado |
| `docs/research/SCI_01_CLAIMS_AUDIT.md` | Markdown | Informe de auditoría actualizado con resultados, tratamientos y decisión SCI-01 |
| `docs/book/partes/parte-*/*.md` | Markdown | Correcciones de texto propuestas (claims sin fuente, cifras erróneas, ambiguedades) |
| `docs/book/anexos/*.md` | Markdown | Anexos revisados si contienen claims materiales |

## Acceptance criteria
- 100% de afirmaciones materiales inventariadas con ID estable.
- Cada claim crítico verificado, acotado como hipótesis/estimación o retirado.
- Ninguna afirmación crítica sin fuente o etiqueta explícita.
- Balances físicos recalculados con límites de sistema, pérdidas y auxiliares documentados.
- Corregido el ejemplo de bombeo (31,2 MWh → ~21,3 MWh con 78% de turbina; 53,2% rendimiento ida-vuelta).
- Agua desalinizada y regenerada >3.500 hm³/año desglosada o marcada como no validada.
- 380.000 M€ presentado como hipótesis de envolvente, no presupuesto validado.
- ROI 2,5x–5,0x y multiplicador >3,1x retirados del lenguaje factual o marcados como hipótesis.
- Decisión SCI-01 cerrada (cerrado o no cerrado con motivos documentados).
- Cambios revisables en un PR sin modificaciones no relacionadas.

## Risks and open questions
- ~767 apariciones numéricas no son 767 claims independientes: requiere desduplicación semántica.
- Algunas cifras bien copiadas pueden no ser comparables por año, geografía, denominador o perímetro.
- Productividad 90–93% Eurozona: falta definir indicador, base, año y área de comparación.
- Cuota ferroviaria 20%: objetivo sin línea base comparable (OTLE/OFE 2024 indica 3,2% en 2024).
- Datos de población, deuda, I+D y dependencia energética no pertenecen al mismo año estadístico.
- 380.000 M€: sin cartera bottom-up, calendario anual, base de precios, OPEX ni flujos de caja.
- No hay emplazamientos validados para las 18 instalaciones (pendiente GIS-01).

## Repository constraints
- Rama: `research/espana-2045-validation-v1`; no commitear directamente a `main`.
- Crear branch dedicado por paquete de trabajo si el diff es grande.
- Abrir PR draft con resumen y riesgos pendientes; no fusionar sin autorización explícita.
- Preservar cambios no relacionados; diffs pequeños y reviewables.
- No exponer credenciales ni datos personales.

## Final report
- Resumen de hallazgos y decisiones.
- Archivos cambiados y rutas.
- Fuentes utilizadas con URL y fecha de acceso.
- Cálculos realizados y resultados.
- Comandos y tests ejecutados con resultados exactos.
- Limitaciones y bloqueadores documentados.
- Enlace al PR draft.
