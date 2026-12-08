# Auditoría de preflight PDF — 8 de diciembre de 2026

**Alcance:** revisión estructural y visual representativa de los dos PDF heredados presentes en el repositorio.  
**No es:** certificación de imprenta, comprobación de todos los requisitos de una plataforma editorial ni aprobación de una edición nueva.

## 1. Resultado ejecutivo

| Archivo | Estructura | Texto | Render | Estado editorial |
|---|---|---|---|---|
| `ESPANA_2045_LIBRO_imprenta.pdf` | `qpdf --check`: PASS | Extracción: PASS | 45 páginas renderizadas; inspección representativa: PASS | **No sincronizado con el manuscrito corregido** |
| `ESPANA_2045_cubierta.pdf` | `qpdf --check`: PASS | Extracción: PASS | 1 página renderizada; inspección visual: PASS | **Geometría y posición de lomo por corregir/verificar** |

Ambos archivos se pueden abrir con PyMuPDF, no están cifrados y no parecen escaneados. Esto solo acredita legibilidad estructural; no acredita calidad editorial ni aptitud para impresión.

## 2. Interior: `ESPANA_2045_LIBRO_imprenta.pdf`

- PDF 1.4; 45 páginas; 70.652 bytes.
- Productor: ReportLab.
- Fecha de creación y modificación registrada: 8 de diciembre de 2026, 14:33 UTC.
- Autor en metadatos: Yago Suyoka.
- Dimensiones de página: 449,008 × 665,008 pt, aproximadamente **6,2362 × 9,2362 pulgadas**.
- MediaBox, CropBox, BleedBox, TrimBox y ArtBox coinciden: no hay cajas independientes que delimiten un área de corte o sangrado.
- Extracción de texto: 52.906 bytes.
- No contiene imágenes rasterizadas listadas por `pdfimages`; la composición es esencialmente tipográfica.
- El PDF no está etiquetado (`Tagged: no`).
- Fuentes: Helvetica, Times-Bold, Times-Roman, Times-Italic, Symbol y ZapfDingbats. Todas aparecen con `emb=no` en `pdffonts`; no están incrustadas.

### Incidencia de sincronización de contenido

En la página 23 del PDF aparece la afirmación:

> Rendimiento de ida y vuelta del bombeo: ~70–85%.

El capítulo 2.7 corregido y el anexo metodológico usan un ejemplo físico distinto y explícito: 50.000 m³ a 200 m equivalen a unos 27,25 MWh de energía potencial ideal; al 78 % de eficiencia turbina-generador se recuperan aproximadamente 21,3 MWh. Si el bombeo consumió 40 MWh, el rendimiento de ciclo completo implícito del ejemplo es **53,2 %**. El 78 % no es el rendimiento *round-trip*. La versión PDF conserva material anterior y debe regenerarse desde el manuscrito y JSON consolidados.

También aparecen en el PDF antiguo cifras de eficiencia para hierro-aire, baterías de flujo y almacenamiento gravitatorio que requieren revisión de fuente, frontera de sistema y madurez. No se deben trasladar automáticamente a la nueva edición.

### Inspección visual

Se renderizaron las 45 páginas a 120 dpi para una hoja de contacto y páginas representativas a 150 dpi. Se revisaron en detalle la primera, la página 23 y la última. No se observó en esas páginas una corrupción gráfica, texto cortado o superposición generalizada. La página 23 presenta composición densa y debe volver a revisarse durante la nueva maquetación. Esta inspección no equivale a una revisión visual de imprenta de todos los detalles de las 45 páginas.

## 3. Cubierta: `ESPANA_2045_cubierta.pdf`

- PDF 1.3; 1 página; 2.054 bytes; no cifrado.
- Metadatos: título `untitled`, autor `anonymous`.
- Dimensiones: 923,301 × 683,008 pt, aproximadamente **12,8236 × 9,4862 pulgadas**.
- MediaBox, CropBox, BleedBox, TrimBox y ArtBox coinciden.
- Fuentes Helvetica y Helvetica-Bold, ambas no incrustadas.
- No hay imágenes listadas; es una cubierta tipográfica simple.

La portada declara formato 6×9 pulgadas. Como comprobación aproximada, si cada panel de cubierta mide 6 pulgadas y se reservan 0,125 pulgadas de sangrado en cada borde exterior, el ancho de 12,8236 pulgadas deja **0,5736 pulgadas** para el lomo. Esa anchura no se ha reconciliado con el interior actual de 45 páginas. La medida final depende de la paginación definitiva, el papel y las especificaciones del impresor.

En el render, el texto vertical de título/autor aparece dentro del panel izquierdo, no claramente centrado sobre la unión que correspondería al lomo. La distribución del lomo, la contraportada y la portada debe rehacerse o verificarse con una plantilla calculada para el número definitivo de páginas. No se aprueba esta cubierta como archivo de impresión.

## 4. Estado de preflight

| Control | Interior | Cubierta |
|---|---|---|
| Archivo existente y no vacío | PASS | PASS |
| `qpdf --check` | PASS | PASS |
| Apertura con PyMuPDF | PASS | PASS |
| Extracción de texto | PASS | PASS |
| Renderización | PASS | PASS |
| Fuentes incrustadas | **WARN: no** | **WARN: no** |
| Estructura etiquetada para accesibilidad | **WARN: no** | **WARN: no** |
| Sincronización con el contenido consolidado | **FAIL: contenido antiguo** | N/A |
| Geometría de cubierta/lomo | N/A | **FAIL: por verificar** |
| Aprobación para publicación | **NO** | **NO** |

## 5. Acciones antes de la edición de imprenta

1. Cerrar la revisión científica, técnica, jurídica, financiera y territorial del manuscrito.
2. Congelar el número final de páginas, tamaño de corte, papel y tipo de encuadernación.
3. Generar el PDF de interior desde el JSON consolidado y verificar que no conserva las afirmaciones antiguas.
4. Generar la cubierta con una plantilla calculada a partir del número final de páginas y la especificación del impresor.
5. Incrustar las fuentes o confirmar expresamente que la imprenta acepta las fuentes estándar sin incrustación.
6. Verificar sangrado, cajas de página, márgenes interiores, lomo, numeración, encabezados, enlaces, tablas, símbolos y caracteres españoles.
7. Renderizar el PDF final completo, inspeccionar páginas de apertura, tablas, fórmulas, cambios de parte, páginas densas y cierre; repetir `qpdf --check`, `pdfinfo`, `pdffonts` y extracción de texto.

**Decisión:** conservar los PDF actuales como artefactos heredados de referencia. No sustituirlos por una supuesta edición final hasta completar las acciones anteriores.
