# Sección 2.2 — Catálogo técnico de instalaciones y criterios de madurez

<!-- El catálogo original conserva 18 identificadores heredados no consecutivos. Esta sección define cómo interpretarlos; no representa 18 proyectos autorizados o financiables. -->

El catálogo maestro enumera 18 conceptos de instalación con identificadores heredados: 01, 02, 03, 04, 05, 06, 08, 10, 12, 17, 23, 24, 26, 28, 29, 31, 33 y 36. La numeración se conserva para mantener trazabilidad; no indica prioridad ni secuencia de despliegue.

### 1. Cómo leer el catálogo

Cada ficha debe identificar: función; entradas y salidas; balance de materia y energía; capacidad nominal y utilización prevista; ubicación candidata; conexión a redes; disponibilidad de recursos; agua y residuos; impacto acumulativo; CAPEX/OPEX; estado de madurez; permisos; riesgos; y criterios de abandono o rediseño.

La madurez se clasifica por componente, no por el nombre completo del conjunto:

- **Comercial:** tecnología disponible con referencias operativas comparables, sin que ello garantice rentabilidad en cualquier emplazamiento.
- **Comercial inicial:** primeras instalaciones o cadena de suministro todavía limitada.
- **Demostración:** integración a escala relevante que debe validar operación, disponibilidad, coste y rendimiento.
- **Piloto:** prueba limitada para resolver incertidumbres técnicas o ambientales.
- **Investigación/exploración:** hipótesis que requiere evidencia experimental; no debe contabilizarse como capacidad desplegable.

### 2. Familias del catálogo

| Familia | IDs | Condición de evaluación |
|---|---|---|
| Hidrógeno, derivados y movilidad | 01, 08, 17, 29 | Demanda industrial contratada, electricidad renovable adicional, agua, compresión, almacenamiento, transporte y coste entregado |
| Agua, desalinización y regeneración | 02 | Fuente, demanda, energía, salmuera, calidad, vertido y coste por uso |
| Bioeconomía, acuicultura y algas | 03, 04, 12, 26 | Disponibilidad sostenible de biomasa/nutrientes, bioseguridad, emisiones, residuos y mercados |
| Redes y almacenamiento | 06, 28, 31, 33 | Servicios de flexibilidad, duración, ciclos, rendimiento, disponibilidad, conexión y coste de sistema |
| Industria y construcción marina | 05, 08 | Contratos, cadena de suministro, seguridad, puertos y compatibilidad ambiental |
| Tecnologías marinas emergentes | 23, 24 | Recurso medido, prototipo, mantenimiento, conexión, permisos y coste nivelado |

### 3. Regla contra el doble cómputo

Una misma capacidad no puede contabilizarse varias veces por aparecer en más de una ficha. La potencia del electrolizador se expresará en MW/GW eléctricos; el almacenamiento de hidrógeno en kg o toneladas y energía química LHV; el almacenamiento eléctrico en MW y MWh, especificando duración y rendimiento; el agua en m³/año y m³ por uso; y la producción industrial en toneladas/año con especificación de producto.

El oxígeno producido por electrólisis será un subproducto estequiométrico, no una venta o suministro útil garantizado. El calor residual solo se contabilizará cuando exista temperatura, caudal, perfil horario, usuario próximo y sistema de recuperación.

### 4. Puerta de inversión

Ninguna instalación pasa a fase de inversión por estar incluida en el catálogo. Cada propuesta debe superar: prefactibilidad; medición del recurso; estudio de red y acceso; evaluación ambiental y territorial; consulta con comunidades afectadas; estudio de demanda y contratos; análisis técnico-económico con sensibilidad; financiación; permisos; y plan de operación y desmantelamiento.

La conexión a red no equivale a energía firme. Red Eléctrica advierte que la capacidad de acceso disponible es informativa y que el permiso y las restricciones reales dependen de estudios y condiciones de operación. Por tanto, las ubicaciones del catálogo son hipótesis para cribado, no emplazamientos seleccionados.

### 5. Referencias y control de versiones

El detalle técnico heredado se conserva en `CATALOGO_PANTAS_GENERADORAS.md`. Las fichas de evaluación están indexadas en [`docs/book/technical-installations/INDEX.md`](../../technical-installations/INDEX.md). Toda modificación deberá conservar el ID, justificar cambios de madurez y registrar las evidencias nuevas.
