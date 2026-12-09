# CRÍTICA DE LIBRO Y CONTEXTO POLÍTICO — ESPAÑA 2045

**Fecha:** 2026-12-08  
**Rama:** `critica/pdf-y-primera-version`  
**Objetivo:** registrar el juicio de primera versión (PDF digital + PDF de imprenta) como insumo para mejorar el sistema de prompts, el manuscrito y el proyecto. No es una aprobación de publicación.

---

## 1. Juicio de crítico de libros (objeto editorial)

**Estado:** borrador maquetado, no libro publicado.

### Lo que funciona
- Generación reproducible desde `scripts/build_pdf.py` sobre `ESPANA_2045_spec_maquetacion.json` y el manifiesto de 30 secciones / 6 partes.
- PDF digital: 98 páginas, ~192 KB; PDF imprenta: 97 páginas, ~192 KB con sangrado de 3 mm.
- Metadatos PDF (título, autora Yago Suyoka, editorial NAIRA STUDIO LTD, idioma es).
- Encabezado y paginación en cada página.
- Tipografía Times-Roman / Times-Bold del spec de maquetación.
- Dedicatoria y colofón presentes.

### Lo que falta / debe mejorar
| Área | Hallazgo | Acción sugerida |
|---|---|---|
| Cubierta | Solo texto centrado, sin elemento gráfico, sin sangrado real de portada, sin lomo calculado | Diseñar cubierta con imagen/tipografía; calcular lomo a partir del conteo final de páginas |
| ISBN | `<PLACEHOLDER>` | Asignar ISBN real antes de imprimir |
| Tablas | Residuos de markdown (`; `), celdas sin alinear | Limpiar conversión markdown → tabla en build_pdf.py o maquetar tablas nativas |
| Imágenes / diagramas / mapas | Ausentes; el catálogo de plantas y los balances no se ilustran | Integrar figuras con fuente, escala, fuente de datos y nota explicativa (prompt 09) |
| Preflight técnico | No se verificó con qpdf/pdfinfo/pdffonts (no instalados en el entorno) | Instalar poppler/qpdf y ejecutar `scripts/preflight_pdfs.sh`; verificar fuentes embebidas, resolución, modo de color, PDF/A si procede |
| Encabezado | Repite "Borrador editorial — no validado para publicación" en cada página | Quitar o condicionar cuando se marque versión candidata |
| Trazabilidad de arte | Gemas de imagen (Gemini_Generated_Image_*.jpeg) en raíz sin ficha de licencia | Verificar derechos de uso y registrar en manifiesto de assets |

**Veredicto editorial:** funcional para revisión interna; no pasa preflight de imprenta ni cumple especificaciones de cubierta/lomo. No marcar listo para imprenta sin verificación técnica independiente.

---

## 2. Juicio de crítico político (contenido y tesis)

**Tesis central:** soberanía material de España hacia 2045, articulada en seis partes: (I) diagnóstico y poder, (II) ciclo físico energía/agua/hidrógeno, (III) soberanía alimentaria y logística, (IV) macroeconomía y financiación, (V) hoja de ruta y riesgos, (VI) anexos.

### Fortalezas del planteamiento
- Estructura clara que vincula diagnóstico institucional con infraestructura física y financiación.
- Propuesta de continuidad más allá del ciclo electoral: Fundación Nacional de Prospectiva y Fondo de Bienes Productivos de la Nación.
- Distinción explícita entre hecho observado, estimación, hipótesis y escenario (prompt 00, sección 2).
- Trazabilidad exigida por el sistema de prompts (cada afirmación con fuente, fecha, unidad, estado de revisión).

### Riesgos políticos y de contenido
1. **Mezcla diagnóstico con propuesta institucional sin distinción suficiente.** El Fondo de Bienes Productivos y la Fundación Nacional se presentan como vehículos concretos sin aclarar qué potestades públicas ya existen vs. cuáles requerirían nueva legislación o mayoría parlamentaria.
2. **Presupuesto de 380.000 M€ sin financiación demostrada.** Aparece como cifra de referencia sin desglose de fuentes, calendario, deuda asociada o impacto en el déficit. Riesgo de presentar una aspiración como dato.
3. **Dependencia de tecnologías emergentes sin permisos ni aceptación territorial.** Hidrógeno, desalización, bombeo hidroeléctrico y almacenamiento se presentan como viables sin evidencia de estudios de impacto ambiental, conexión de red o aceptación social.
4. **Marco tecnocéntrico con poca presencia de actores sociales.** Ausente tratamiento de sindicatos, cooperativas, consumidores, distribución de beneficios territoriales y conflicto de usos del suelo.
5. **Confusión potencial entre ahorros, ingresos, externalidades y retorno.** El roadmap advierte del doble contaje, pero el manuscrito aún no ha superado la fase 2 (auditoría de afirmaciones) ni la fase 4 (modelo económico-financiero).

### Requisito previo a publicar
Superar las puertas de aceptación del roadmap editorial, especialmente:
- Fase 2: 100 % de afirmaciones materiales clasificadas con fuente o etiqueta explícita.
- Fase 4: flujos de caja y financiación conciliados; ROI definido sin confunde deuda/ahorro/retorno.
- Fase 6: no presentar como vigente norma derogada ni como competencia potestad inexistente.
- Fase 11-12: PDF aprobado en preflight, ISBN confirmado, créditos y derechos validados por la persona titular.

---

## 3. Insumos para el sistema de prompts

- Mantener `00_MASTER_SYSTEM.md` como entrada obligatoria antes de cualquier trabajo de dominio.
- Usar `13_TASK_BRIEF_TEMPLATE.md` para encargar la revisión de cada parte con criterios de aceptación concretos.
- Ejecutar `validate_book.py` y `build_book.py --check` antes de regenerar PDFs.
- Instalar herramientas de preflight (qpdf, poppler-utils) y ejecutar `scripts/preflight_pdfs.sh` antes de etiquetar versión candidata.
- No commitear directamente a `main`; abrir PR draft y requerir aprobación explícita antes de fusionar.

---

**Siguiente acción propuesta:** crear una tarea breve (prompt 13) para limpiar las tablas del build_pdf.py y agregar verificación de preflight, y otra para auditar el presupuesto de 380.000 M€ con el prompt 06 (Economic & Financial Reviewer).
