# PDF-01 — Bloqueos de producción y criterios de preflight

**Fecha de corte:** 8 de diciembre de 2026  
**Estado:** bloqueado; PDF heredado no aprobado para imprenta.

## 1. Archivos heredados revisados

- Interior: `ESPANA_2045_LIBRO_imprenta.pdf`
- Cubierta: `ESPANA_2045_cubierta.pdf`

El informe de preflight de 8-12-2026 registra para el interior 45 páginas, tamaño aproximado 6,2362 × 9,2362 pulgadas, PDF 1.4 y fuentes estándar no incrustadas. La cubierta declara un tamaño aproximado de 12,8236 × 9,4862 pulgadas y no está reconciliada con la paginación final. El interior conserva una afirmación antigua de rendimiento de bombeo que debe cotejarse y corregirse desde el manuscrito canónico.

## 2. Bloqueos

1. Texto no congelado: SCI-01, ENG-01, FIN-01, LEG-01, GIS-01 y ED-01 no están cerrados.
2. Fuentes no incrustadas en el interior: riesgo de sustitución tipográfica.
3. Lomo: debe calcularse con la plantilla de imprenta, papel, número final de páginas y especificación del proveedor.
4. Cubierta: revisar sangrado, zona segura, código de barras, lomo, orientación y centrado del texto vertical.
5. PDF etiquetado/accesibilidad: no se acredita estructura etiquetada.
6. Imágenes y gráficos: verificar resolución efectiva, derechos, color y sangrado.
7. Metadatos: autor, título, edición, ISBN y sello deben coincidir con la ficha editorial definitiva.

## 3. Criterios de aceptación

- Regenerar interior y cubierta desde manuscrito y especificación congelados.
- Confirmar tamaño de corte, sangrado y caja de página con el proveedor de impresión.
- Incrustar o subconfigurar legalmente todas las fuentes.
- Verificar fuentes, imágenes, transparencias, perfiles de color y resolución.
- Validar páginas en blanco, encabezados, pies, viudas/huérfanas, tablas, enlaces y numeración.
- Recalcular lomo a partir de paginación definitiva y papel elegido; no inferirlo del PDF antiguo.
- Renderizar todas las páginas o un muestreo aprobado, además de revisar portada/lomo/contraportada.
- Ejecutar `qpdf --check`, `pdfinfo -box`, `pdffonts`, `pdfimages -list` y extracción de texto.
- Entregar reporte de preflight, fuentes/licencias y archivos finales.

## 4. Decisión PDF-01

**Bloqueado.** No regenerar una edición final a partir del PDF heredado ni presentar el archivo actual como listo para imprenta. La producción final se realizará después de cerrar contenido, metadatos y especificaciones del proveedor.
