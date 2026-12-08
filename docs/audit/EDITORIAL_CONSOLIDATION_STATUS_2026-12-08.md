# Estado de consolidación editorial — 8 de diciembre de 2026

## Estado general

La arquitectura de trabajo se ha consolidado en **6 partes, 30 secciones y 6 anexos**. Se han creado borradores de todas las secciones y un índice canónico, pero no se ha completado la revisión externa ni se ha aprobado una edición para publicación.

La PR #1 permanece abierta y en borrador. El trabajo está aislado en `docs/consolidacion-editorial-v3`; `main` no se ha fusionado ni modificado por esta tarea.

## Entregables de esta fase

- Manifiesto canónico: `docs/book/sections_manifest.json`.
- Índice editorial: `docs/book/INDEX.md`.
- Manuscrito consolidado: `ESPANA_2045_LIBRO_COMPLETO.md`, generado desde el manifiesto.
- JSON de maquetación: `ESPANA_2045_spec_maquetacion.json`, regenerado desde las mismas 30 secciones, preservando autora, editorial e ISBN provisional.
- Generador reproducible: `scripts/build_book.py`.
- Validador estructural ampliado: `scripts/validate_book.py`.
- Pruebas unitarias: `tests/test_build_book.py`.
- 18 fichas técnicas conceptuales en `docs/book/technical-installations/`.
- Seis anexos: fuentes, glosario, metodología de balances, checklist de actores, marco legal y preguntas frecuentes.
- Auditoría PDF: `docs/audit/PDF_PREFLIGHT_2026-12-08.md`.

## Correcciones técnicas incorporadas

1. Bombeo: se distingue energía potencial (27,25 MWh en el ejemplo), salida turbina-generador (~21,3 MWh al 78 %) y rendimiento de ciclo completo implícito (~53,2 % si se consumen 40 MWh).
2. Oxígeno de electrólisis: se trata como cantidad estequiométrica teórica, no como producto vendible o suministro disponible sin recuperación, acondicionamiento, logística y demanda.
3. Ósmosis inversa: la transferencia de presión de un ERD no se presenta como ahorro total de planta.
4. Hidrógeno: se separan potencia de electrólisis, producción en masa, almacenamiento, contenido químico LHV/HHV y consumos de agua.
5. Almacenamiento: se distinguen MW, MWh, duración, rendimiento, disponibilidad y madurez por tecnología.
6. Instituciones: una fundación pública no recibe potestades públicas por su denominación; los nuevos vehículos quedan como alternativas sometidas a evaluación jurídica y fiscal.
7. Fondos europeos: el Mecanismo de Recuperación y Resiliencia se describe como mecanismo en cierre tras las fechas límite de 2026, no como una convocatoria abierta para nuevos proyectos.
8. Pesca y acuicultura: se incorporan datos MAPA referidos a 2024 y se mantienen separadas las definiciones de renta, producción y empleo.

## Fichas técnicas: alcance y limitación

Las 18 fichas incluyen función, entradas/salidas, madurez preliminar, variables de dimensionamiento, riesgos, puertas de viabilidad y datos faltantes. Son fichas de evaluación conceptual, no expedientes de ingeniería completos. Aún faltan localizaciones, capacidades, balances por emplazamiento, CAPEX/OPEX, permisos, contratos, cronogramas y garantías para la mayoría de los conceptos.

## Validación automatizada

El flujo de GitHub Actions compila el manuscrito y el JSON, verifica reproducibilidad, valida las 30 secciones, las 18 fichas, la estructura de seis partes, los metadatos editoriales, el balance corregido, el modelo aritmético y los tests unitarios. El preflight automatizado de PDF también comprueba estructura, extracción y render de páginas representativas.

La validación automatizada es estructural. No sustituye una revisión científica independiente, un dictamen jurídico, una auditoría de proyecto, una evaluación de impacto, una auditoría financiera ni una aprobación de imprenta.

## Trabajo pendiente antes de publicación

### Revisión científica y técnica
- Verificar todas las cifras de diagnóstico y las afirmaciones del registro de claims.
- Revisar consumos específicos, eficiencias y supuestos de operación en cada tecnología.
- Desarrollar balances de proceso, diagramas, dimensionamiento y referencias operativas de las 18 instalaciones.
- Ejecutar simulaciones horarias y análisis de escenarios de sistema.

### Viabilidad territorial
- Sustituir hipótesis regionales por estudios de parcela, cuenca, zona marina y nodo de red.
- Comprobar capacidad y condiciones de acceso, disponibilidad hídrica, biodiversidad, usos del suelo y efectos acumulativos.
- Completar participación local y análisis de distribución de costes y beneficios.

### Finanzas y política pública
- Separar euros nominales/constantes y fijar año base.
- Completar CAPEX, OPEX, costes de conexión, mantenimiento, reposición, financiación y contingencias.
- Justificar tasa de descuento, ingresos, escenarios, deuda y pasivos fiscales.
- Sustituir las metas SMART provisionales por líneas base y metas auditables, con responsable y método.

### Revisión jurídica y externa
- Comprobar vigencia normativa estatal, autonómica y europea a fecha de publicación.
- Encargar revisión externa de competencias, contratación, ayudas de Estado, concesiones, agua, pesca, energía y emergencias.
- Someter el manuscrito a revisión técnica y económica independiente y documentar las respuestas.

### Edición y PDF
- Los PDF de imprenta y cubierta existentes superan las pruebas estructurales, pero están desincronizados y no se aprueban para una nueva edición.
- El interior antiguo mantiene una afirmación de rendimiento de bombeo no reconciliada con el balance corregido; las fuentes no están incrustadas.
- La cubierta necesita recalcular el lomo con la paginación y el papel definitivos.
- Generar y revisar el PDF de imprenta solo después de cerrar contenido y diseño.

## Regla de publicación

No marcar el libro como «final», «validado» o «apto para imprenta» hasta que el expediente contenga revisión científica, técnica, jurídica, financiera, territorial, editorial y de preflight firmada o trazable.
