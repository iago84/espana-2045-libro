# ESPAÑA 2045

**Soberanía material, arquitectura del poder y transición estratégica**

Proyecto editorial de prospectiva nacional con horizonte 2045. El manuscrito aborda gobernanza, energía, agua, soberanía agroalimentaria, logística, financiación y hoja de ruta.

> **Estado editorial:** en consolidación. Los documentos y cifras actuales son material de trabajo; no deben interpretarse como una propuesta oficial ni como datos auditados.

## Fuentes principales
- [Manuscrito completo](ESPANA_2045_LIBRO_COMPLETO.md)
- [Arquitectura modular](modulos/00_INDICE_Y_ARQUITECTURA.md)
- [Catálogo de instalaciones](CATALOGO_PANTAS_GENERADORAS.md)
- [Especificación de maquetación](ESPANA_2045_spec_maquetacion.json)

## Estructura vigente del manuscrito
El índice y los módulos Markdown contienen **5 partes y 11 módulos**. La especificación JSON, en cambio, contiene **6 partes y 30 secciones**, incluida una Parte VI de anexos y fuentes. La discrepancia no es que la especificación 6/30 no exista, sino que no está sincronizada con el manuscrito modular. El catálogo enumera **18 instalaciones**, aunque el prompt y el commit las describen como 19.

El catálogo enumera actualmente **18 instalaciones**, con identificadores heredados no consecutivos. No se inventará una instalación número 19 para completar el recuento.

## Estado de consolidación
Consulta [docs/audit/BASELINE.md](docs/audit/BASELINE.md) para el inventario, las discrepancias y las reglas de revisión.

## Principios editoriales
1. Diferenciar hechos observados, estimaciones, hipótesis y objetivos.
2. Asociar cada dato cuantitativo con fuente primaria, fecha, unidad y metodología.
3. No presentar sinergias técnicas como viabilidad económica demostrada.
4. Respetar los balances de masa y energía, incluyendo pérdidas y consumos auxiliares.
5. Mantener el manuscrito legible y desplazar cálculos extensos a cuadernos técnicos.
6. No sustituir ni publicar PDFs finales hasta validar fuentes, contenido, maquetación y derechos.

## Validación local
Requiere Python 3.10+ y biblioteca estándar:

```bash
python scripts/validate_book.py
```

El validador comprueba la coherencia del inventario y los recuentos documentales. No certifica la veracidad científica ni económica de las afirmaciones.
