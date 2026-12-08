# Auditoría de línea base — ESPAÑA 2045

**Fecha de revisión:** 2026-12-08  
**Rama de trabajo:** `docs/consolidacion-editorial-v3`  
**Commit base:** `6883110dc716985ab311a336b550fdc5ddba6078`

## 1. Alcance

Revisión de solo lectura del árbol versionado en `main`, su manuscrito, índice modular, catálogo de instalaciones, prompt de expansión y especificación JSON. Esta fase no certifica el PDF de imprenta: el conector de GitHub permite leer archivos de texto, pero no descargar los PDF binarios para inspeccionar páginas, sangrado o fuentes incrustadas.

## 2. Inventario observado

- Índice modular y directorio `modulos/`: 5 partes y 11 módulos Markdown.
- Manuscrito completo Markdown en la raíz, con la misma arquitectura modular de 5 partes.
- Especificación JSON de maquetación: 6 partes y 30 secciones (incluye Parte VI de anexos y fuentes).
- Catálogo de instalaciones: 18 fichas/identificadores.
- Especificación JSON de maquetación.
- PDF de imprenta y PDF de cubierta, pendientes de inspección binaria.
- No hay README en el árbol de partida.
- No se observa suite de validación automatizada en el árbol de partida.

## 3. Discrepancias confirmadas

| Elemento | Afirmación heredada | Evidencia versionada | Acción |
|---|---|---|---|
| Arquitectura | Commit: 6 partes / 30 módulos; prompt: 6 / 30 | JSON: 6 partes / 30 secciones; índice y manuscrito modular: 5 partes / 11 módulos | La especificación sí contiene 6/30 secciones; la fuente Markdown modular no está sincronizada con la Parte VI ni con los 30 apartados |
| Catálogo | 19 instalaciones | 18 identificadores: 01, 02, 03, 04, 05, 06, 08, 10, 12, 17, 23, 24, 26, 28, 29, 31, 33, 36 | Registrar 18; investigar si falta una ficha histórica |
| Identificadores | Secuencia irregular | Numeración heredada con huecos | No renumerar hasta rastrear referencias cruzadas |
| Maquetación | JSON listo para edición final | ISBN placeholder; campos y contenido necesitan validación | Tratar como especificación de trabajo |
| Autoría | Campo `autora` en JSON: “Yago Suyoka” | No existe una política editorial de créditos documentada | Confirmar nombre, forma de crédito y titularidad antes de publicar |

## 4. Hallazgos técnicos que requieren revisión

### Energía
- Separar energía eléctrica, energía térmica y energía química en todos los balances.
- Las eficiencias deben indicar frontera del sistema, condiciones y fuente.
- El almacenamiento no es generación: contabilizar pérdidas de carga/descarga y consumos auxiliares.
- El hidrógeno es un vector energético; su producción, compresión, almacenamiento y reconversión tienen consumos y pérdidas.

### Agua y salmuera
- Distinguir agua marina, salobre, regenerada y potable.
- Definir recuperación de agua, consumo específico (kWh/m³), calidad del agua y gestión del concentrado.
- No presentar la recuperación de minerales de salmuera como negocio demostrado sin composición, proceso, recuperación, pureza, coste y evaluación ambiental.

### Hidrógeno y subproductos
- No asumir que toda red de gas admite un porcentaje genérico de mezcla: depende de regulación, materiales, equipos y uso final.
- Cuantificar oxígeno coproducto y evaluar pureza, acondicionamiento, logística y demanda local antes de atribuirle valor comercial.
- Separar madurez comercial de componentes individuales y madurez del sistema integrado.

### Residuos, biomasa y carbono
- Definir qué fracciones son residuo no reciclable y demostrar compatibilidad con jerarquía de residuos.
- Distinguir carbono biogénico y fósil, emisiones de proceso y balance neto de ciclo de vida.
- Evitar describir captura y utilización de CO₂ como eliminación permanente si el carbono vuelve a emitirse.

### Economía y política pública
- El modelo de inversión de 380.000 M€ y los ROI sectoriales son hipótesis de planificación, no estimaciones verificadas.
- La reasignación de gasto público, absorción de fondos UE, reducción de deuda y multiplicadores requieren escenarios, fuentes y análisis de sensibilidad.
- Las propuestas institucionales deben contrastarse con Constitución, distribución competencial, normativa europea y contratación pública. No presentar mecanismos jurídicos como aprobables sin dictamen.

## 5. Reglas de evidencia

Cada afirmación cuantitativa deberá registrar:
- indicador y definición;
- valor, unidad y periodo;
- territorio y población estadística;
- fuente primaria y URL;
- fecha de consulta/publicación;
- método de cálculo y transformaciones;
- incertidumbre o rango;
- etiqueta: observado, estimado, escenario, objetivo o hipótesis.

## 6. Separación editorial

- **Libro principal:** tesis, contexto, decisiones, escenarios y síntesis comprensible.
- **Cuadernos técnicos:** balances, dimensionamiento, supuestos, CAPEX/OPEX, modelos y sensibilidad.
- **Anexo de evidencia:** fuentes primarias, series, definiciones, fecha de corte y trazabilidad.

## 7. Pendientes de esta auditoría

1. Confirmar si existe una 19.ª instalación; el catálogo enumera 18. Sincronizar la arquitectura Markdown 5/11 con la especificación JSON 6/30.
2. Auditar el PDF y cubierta con herramientas capaces de leer PDF binario.
3. Revisar todas las cifras del manuscrito frente a fuentes primarias actuales.
4. Verificar el JSON con el esquema real del motor de maquetación U3_book_layout.
5. Confirmar créditos editoriales, titularidad, licencias y derechos de imágenes.
6. Desarrollar modelo económico reproducible antes de presentar retornos como resultados.

## 8. Límite de esta entrega

Esta rama consolida documentación y controles básicos. No reescribe las tesis políticas, no modifica cifras de contenido principal y no certifica la viabilidad técnica, jurídica o financiera del plan.
