# ESPAÑA 2045 — TASK BRIEF: G2 Ingeniería (balances físicos con perfiles horarios 8.760 h)

## Objective
Completar la puerta G2 (Ingeniería) del plan de validación: construir balances físicos reproducibles de agua, hidrógeno y electricidad con resolución horaria (8.760 h/año), separando nombreplate (capacidad nominal) de salida real efectiva, e integrar las seis instalaciones prioritarias del catálogo en un balance de sistema único.

## Context
- Rama de trabajo: `research/espana-2045-validation-v1` (no `main`).
- Documentos de referencia: `docs/research/ENG-01-AUDITORIA-INGENIERIA.md`, `docs/research/PLANT_01_18_INSTALLATIONS_AUDIT.md`, `docs/research/SYS_01_INTEGRATED_WATER_SOLAR_HYDROGEN_PUMPED_STORAGE.md`, `docs/research/FIN-01-AUDITORIA-ECONOMICA.md`, `docs/research/SCI-01-CIERRE-PROVISIONAL.md`, `docs/research/PLANT_01_DESIGN_BASIS_*.md` (6 bases de diseño).
- Estado: SCI-01 provisional (pendiente verificación externa de 22 claims). ENG-01 parcial: balances de ejemplo 100 MWh verificados, pero no hay balance nacional integrado ni simulación horaria.
- Las 6 instalaciones prioritarias: 01 electrólisis (100 MW), 02 desalación (20.000 m³/d), 06 microred BESS (20 MW/80 MWh), 17 logística H₂ (2 t/d), 29 buffer H₂ (10 t), 33 bombeo reversible (50.000 m³ / 200 m).

## Scope
- Definir protocolo de modelización horaria (8.760 h) para el ciclo agua–solar–hidrógeno–bombeo.
- Para cada instalación prioritaria: establecer límites de sistema, nombreplate vs salida real, eficiencias, pérdidas, auxiliares, disponibilidad, factores de carga.
- Construir balance integrado de sistema (SYS-01 ampliado): electricidad, agua, H₂, almacenamiento, con perfiles de recurso y demanda trazables.
- Identificar incompatibilidades cuantitativas (producción H₂ vs salida portuaria, buffer 10 t vs desacoplamiento, desaladora vs demanda electrólisis) y proponer resolución.
- Documentar assumptions, fuentes de perfiles (AEMET, REE, MITECO) y límites de validez.
- No certificar ingeniería de detalle; no asignar emplazamientos definitivos (pendiente GIS-01); no presentar como proyectos viables sin evidencia.

## Non-goals
- No simular operación real con datos meteorológicos de un emplazamiento concreto (pendiente GIS-01).
- No calcular CAPEX/OPEX cerrado (pendiente FIN-01 modelo bottom-up).
- No asignar TRL comercial a integraciones sin evidencia.
- No fusionar a `main` ni publicar sin aprobación explícita.

## Required specialist prompts
- `docs/prompts/00_MASTER_SYSTEM.md` (entrada obligatoria).
- `docs/prompts/05_TECHNICAL_ENGINEERING_REVIEWER.md` (método, límites, EIR principles).
- `docs/prompts/04_FACT_CHECK_AND_CLAIMS_AUDITOR.md` (verificación de claims cuantitativos).
- `docs/prompts/13_TASK_BRIEF_TEMPLATE.md` (esta ficha).

## Evidence requirements
- Perfiles horarios de recurso solar/eólico: AEMET, REE, con fecha y resolución.
- Perfiles horarios de demanda de agua, electricidad y H₂: fuentes oficiales o hipótesis explícitamente etiquetadas.
- Eficiencias de equipos: fabricantes, estándares, estudios independientes (con cita).
- Cada cifra debe llevar: unidad, frontera del sistema, año de referencia, fuente, incertidumbre.

## Files and outputs
| Path | Formato | Descripción |
|------|---------|-------------|
| `docs/research/G2-01-PROTOCOLO-HORARIO-8760.md` | Markdown | Protocolo de modelización horaria, límites, assumptions |
| `docs/research/G2-02-BALANCE-AGUA-H2-ELECTRICIDAD.md` | Markdown | Balance integrado por nodo y periodo horario |
| `docs/research/G2-03-NOMBREPLATE-VS-SALIDA-REAL.md` | Markdown | Tabla por instalación: nombreplate vs salida real efectiva |
| `docs/research/G2-04-RESOLUCION-INCOMPATIBILIDADES.md` | Markdown | Resolución de las 3 incompatibilidades de SYS-01 |
| `scripts/g2_horario_modelo.py` (opcional) | Python | Esqueleto de modelo horario si se decide automatizar |

## Acceptance criteria
- Cada instalación tiene límites de sistema declarados (inputs, outputs, pérdidas, auxiliares).
- Nombreplate y salida real distinguidos explícitamente para cada tecnología.
- Balance integrado cierra masa y energía por periodo horario (o se documentan los desajustes con causa).
- Las 3 incompatibilidades de SYS-01 resueltas o documentadas como bloqueadores con próxima acción.
- Perfiles horarios trazables a fuente o etiquetados como sintéticos/hipotésicos.
- Ninguna afirmación presentada como hecho demostrado sin fuente primaria.
- Resultados revisables en PR sin modificaciones no relacionadas.

## Risks and open questions
- No hay datos meteorológicos horarios de un emplazamiento concreto (pendiente GIS-01).
- Los perfiles de demanda de H₂ y agua son hipótesis hasta validar contratos de offtake.
- La interacción entre desalación, electrólisis y bombeo compite por el mismo excedente eléctrico; requiere modelo de despacho.
- No hay validación independiente de ingeniería (pendiente revisión externa EXT-01).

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
