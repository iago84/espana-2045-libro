# ESPAÑA 2045

**Soberanía material, arquitectura del poder y transición estratégica**

Proyecto editorial de prospectiva nacional con horizonte 2045. El manuscrito aborda gobernanza, energía, agua, soberanía agroalimentaria, logística, financiación y hoja de ruta.

> **Estado editorial:** en consolidación. Los documentos y cifras actuales son material de trabajo; no deben interpretarse como una propuesta oficial ni como datos auditados en su totalidad.

## Documentos principales
- [Índice editorial canónico de seis partes y treinta secciones](docs/book/INDEX.md)
- [Manuscrito en migración editorial](docs/book/partes/)
- [Manuscrito completo](ESPANA_2045_LIBRO_COMPLETO.md)
- [Arquitectura modular actual](modulos/00_INDICE_Y_ARQUITECTURA.md)
- [Manifiesto de contenido y correspondencias](docs/architecture/CONTENT_MANIFEST.md)
- [Roadmap editorial integral](docs/ROADMAP_EDITORIAL.md)
- [Catálogo de instalaciones](CATALOGO_PANTAS_GENERADORAS.md)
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
El índice y los módulos Markdown contienen **5 partes y 11 módulos**. La especificación JSON contiene **6 partes y 30 secciones**, incluida una Parte VI de anexos y fuentes. Son niveles de granularidad diferentes; no deben tratarse como recuentos equivalentes. La correspondencia y las decisiones pendientes están documentadas en `docs/architecture/CONTENT_MANIFEST.md`.

El catálogo enumera actualmente **18 tipos de plantas e instalaciones**, con identificadores heredados no consecutivos. No se inventará una instalación número 19 para completar el recuento.

## Estado de consolidación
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
