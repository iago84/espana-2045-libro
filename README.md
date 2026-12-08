# ESPAÑA 2045

**Soberanía material, arquitectura del poder y transición estratégica**

Proyecto editorial de prospectiva nacional con horizonte 2045. El manuscrito aborda gobernanza, energía, agua, soberanía agroalimentaria, logística, financiación y hoja de ruta.

> **Estado editorial:** consolidación integrada en `main`; validación científica, técnica, financiera, territorial y jurídica en curso. Los documentos y cifras actuales son material de trabajo; no deben interpretarse como una propuesta oficial ni como datos auditados en su totalidad.

## Documentos principales
- [Índice editorial canónico de seis partes y treinta secciones](docs/book/INDEX.md)
- [Manuscrito en migración editorial](docs/book/partes/)
- [Manifiesto canónico de 30 secciones](docs/book/sections_manifest.json)
- [Índice de las 18 fichas técnicas](docs/book/technical-installations/INDEX.md)
- [Generador del manuscrito y JSON](scripts/build_book.py)
- [Manuscrito completo](ESPANA_2045_LIBRO_COMPLETO.md)
- [Arquitectura modular actual](modulos/00_INDICE_Y_ARQUITECTURA.md)
- [Manifiesto de contenido y correspondencias](docs/architecture/CONTENT_MANIFEST.md)
- [Roadmap editorial integral](docs/ROADMAP_EDITORIAL.md)\n- [Plan operativo de validación integral](docs/research/VALIDATION_PLAN.md)
- [Especificación de maquetación](ESPANA_2045_spec_maquetacion.json)
- [Registro de afirmaciones](technical/reviews/CLAIMS_REGISTER.md)
- [Primera auditoría factual y de balances](docs/audit/INITIAL_FACT_CHECK_2026-12.md)
- [Análisis de cobertura y lagunas 5/11 frente a 6/30](docs/audit/STRUCTURE_CONTENT_GAP_ANALYSIS.md)
- [Revisión técnica inicial del ciclo físico](technical/reviews/ENGINEERING_REVIEW_CYCLE_PHYSICAL.md)
- [Auditoría financiera inicial](technical/reviews/FINANCIAL_MODEL_AUDIT.md)
- [Revisión jurídica y regulatoria inicial](technical/reviews/LEGAL_REGULATORY_REVIEW_INITIAL.md)
- [Revisión territorial inicial](technical/reviews/TERRITORIAL_FEASIBILITY_REVIEW_INITIAL.md)
- [Modelo financiero base (datos)](technical/finance/baseline.json)

## Estructura documental
Los **11 módulos heredados** siguen conservados como fuentes de trabajo. La nueva arquitectura editorial adopta **6 partes y 30 secciones**, cuya lista maestra es `docs/book/sections_manifest.json`. El manuscrito completo y la especificación JSON se compilan desde esos 30 archivos mediante `scripts/build_book.py`; se mantienen los metadatos editoriales y el formato de maquetación.

El catálogo conserva **18 identificadores de instalaciones no consecutivos**. Las 18 fichas individuales clasifican función, entradas/salidas, madurez, KPI, riesgos y puertas de inversión; no representan proyectos ejecutivos.

## Fuentes heredadas archivadas
- [Catálogo maestro heredado de instalaciones](docs/archive/legacy/CATALOGO_PANTAS_GENERADORAS.md) — referencia histórica; no es la fuente técnica vigente.
- [Prompt heredado para expansión del catálogo](docs/archive/legacy/PROMPT_GPT_PLANTAS_GENERADORAS.md) — obsoleto; describe una arquitectura anterior de 5 partes y 11 módulos.

## Estado de consolidación\nLa fase activa se desarrolla en `research/espana-2045-validation-v1`; `main` permanece como línea base estable. El plan de trabajo, entregables y puertas de calidad está en [VALIDATION_PLAN.md](docs/research/VALIDATION_PLAN.md).
Consulta [docs/audit/BASELINE.md](docs/audit/BASELINE.md), el [registro de afirmaciones](technical/reviews/CLAIMS_REGISTER.md) y la [primera auditoría factual](docs/audit/INITIAL_FACT_CHECK_2026-12.md). La verificación científica, económica, territorial y jurídica sigue en curso.

## Principios editoriales
1. Diferenciar hechos observados, estimaciones, hipótesis y objetivos.
2. Asociar cada dato cuantitativo con fuente primaria, fecha, unidad y metodología.
3. No presentar sinergias técnicas como viabilidad económica demostrada.
4. Respetar balances de masa y energía, incluyendo pérdidas y consumos auxiliares.
5. Mantener el manuscrito legible y desplazar cálculos extensos a anexos técnicos reproducibles.
6. No sustituir ni publicar PDFs finales hasta validar fuentes, contenido, maquetación y derechos.

## Validación local
Requiere Python 3.10+ y biblioteca estándar:

```bash
python scripts/validate_book.py
python scripts/finance_baseline.py
python -m unittest discover -s tests -p 'test_*.py' -v
```

El validador comprueba la coherencia del inventario y los recuentos documentales. No certifica la veracidad científica ni económica de las afirmaciones. Su ejecución en un checkout local sigue pendiente.


## Validación integral (rama de investigación)

La auditoría y sus entregables operativos están en [docs/research/VALIDATION_PLAN.md](docs/research/VALIDATION_PLAN.md). Informes iniciales: SCI-01, ENG-01, PLANT-01, FIN-01, GIS-01, LEG-01, ED-01 y PDF-01. Esta fase no aprueba publicación ni imprenta.


## Programa EIR — Estaciones Intermodales de Recursos

Nueva línea conceptual en la rama de investigación:
- [EIR-00 — Concepto maestro](docs/research/EIR_00_CONCEPT_MASTER.md)
- [EIR-ARCH — Arquitectura, muelles y crecimiento vertical](docs/research/EIR_01_ARCHITECTURE.md)
- [EIR-FLOW — Diagramas y balances](docs/research/EIR_02_FLOW_BALANCES.md)
- [EIR-SCALE — Tipologías y escalado](docs/research/EIR_03_SCALE_CATALOGUE.md)
- [EIR-AUTONOMY — Microred y resiliencia](docs/research/EIR_04_AUTONOMY_MICROGRID.md)
- [EIR-ECONOMICS — CAPEX y cartera preliminar](docs/research/EIR_05_ECONOMICS_PORTFOLIO.md)
- [EIR-DECISIONS — Decisiones, riesgos y siguientes estudios](docs/research/EIR_06_DECISIONS_AND_RISKS.md)
- [Modelo de escenarios EIR (JSON)](technical/finance/eir_portfolio_scenarios.json)
- [Calculadora reproducible de cartera](scripts/eir_portfolio_model.py)

Los escenarios financieros son cribado aritmético y excluyen generación renovable, grandes refuerzos de red y OPEX. No son presupuestos llave en mano ni una autorización de inversión.


### EIR-01 — Ingeniería conceptual FEED

- [EIR-01A — Captación marina e hidráulica](docs/research/EIR_07_FEED_HYDRAULICS.md)
- [EIR-01B — Secciones, cisternas y crecimiento vertical](docs/research/EIR_08_STRUCTURAL_SECTIONS.md)
- [EIR-01C — Simulación horaria 8.760 h](docs/research/EIR_09_HOURLY_MODEL.md)
- [Referencia hidráulica](technical/engineering/eir_hydraulic_reference.json)
- [Referencia estructural](technical/engineering/eir_structural_reference.json)
- [Calculadora hidráulica](scripts/eir_hydraulic_screen.py)
- [Calculadora hidrostática](scripts/eir_structural_screen.py)
- [Simulador horario](scripts/eir_hourly_simulator.py)

Comandos reproducibles:
```bash
python scripts/eir_hydraulic_screen.py
python scripts/eir_structural_screen.py
python scripts/eir_hourly_simulator.py
python -m unittest discover -s tests -p 'test_*.py' -v
```

Los modelos son prototipos transparentes de cribado. El perfil horario sintético no representa el clima de ningún municipio ni sustituye datos meteorológicos, curvas de fabricante, estudios geotécnicos o ingeniería firmada.


### EIR — consolidación y simulador (8-12-2026)

- [Memoria consolidada, decisiones y backlog EIR-10](docs/research/EIR_10_HISTORY_DECISIONS_AND_BACKLOG.md)
- [EIR-I demostradora y estrategia de negocio EIR-11](docs/research/EIR_11_DEMONSTRATOR_AND_BUSINESS_CASE.md)
- [Especificación del EIR Simulator](docs/research/EIR_SIMULATOR_PRODUCT_SPEC.md)
- [Esquema de datos del simulador](docs/research/EIR_SIMULATOR_DATA_SCHEMA.md)
- [Prompt pack para TRAE y KiloCode](docs/research/PROMPT_PACK_EIR_TRae_KILOCODE.md)
- [Handoff de implementación EIR-12](docs/research/EIR_12_IMPLEMENTATION_HANDOFF.md)

La aplicación está especificada para desarrollo local-first. El motor horario existente requiere correcciones de balance antes de usarse para decisiones. La documentación no equivale a una planta validada ni a una oportunidad de inversión aprobada.
