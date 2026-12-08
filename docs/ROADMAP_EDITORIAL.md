# Roadmap editorial integral — ESPAÑA 2045

**Estado:** consolidación editorial integrada en `main`; validación científica, técnica, financiera, territorial y jurídica en curso.  
**Rama de trabajo actual:** `research/espana-2045-validation-v1`.  
**Integración:** PR #1 fusionada el 8-12-2026; commit base `05189b1c34f49568c18fea35ca00a6ed61ec3bd3`.  
**Plan operativo de esta fase:** [docs/research/VALIDATION_PLAN.md](research/VALIDATION_PLAN.md).  
**Objetivo:** producir una edición española rigurosa, trazable y publicable, y una edición inglesa equivalente.

## Principios de trabajo

1. **Fuente única de verdad:** el manifiesto editorial define la estructura; el manuscrito es el texto maestro; la especificación JSON es un artefacto de maquetación derivado y validado.
2. **No inventar ni maquillar:** toda cifra sin respaldo queda marcada como hipótesis, estimación o pendiente. No se convierte una aspiración en un dato.
3. **Separar niveles de madurez:** tecnología comercial, demostración, piloto, investigación y concepto no son categorías intercambiables.
4. **Trazabilidad:** cada afirmación material tendrá identificador, fuente, fecha, unidad, ámbito, método y estado de revisión.
5. **Conservar el historial:** cambios sustantivos en cifras, hipótesis, autoría, título, diseño o alcance quedan documentados. No se altera `main` ni se fusiona la PR sin autorización explícita.
6. **Reproducibilidad:** modelos, tablas y gráficos deben poder recalcularse desde datos y supuestos documentados.
7. **Independencia editorial:** la revisión no presupone que todas las propuestas sean viables; puede recomendar corregir, acotar, aplazar o retirar una tesis.

## Fases, entregables y puertas de calidad

| Fase | Trabajo | Entregables | Puerta de aceptación |
|---|---|---|---|
| 0. Gobierno del proyecto | Congelar línea base, responsables, convenciones, versionado y registro de decisiones | Roadmap, manifiesto, registro de decisiones y matriz de estado | No hay dos índices compitiendo ni cambios sin trazabilidad |
| 1. Arquitectura y completitud | Conciliar 5 partes/11 módulos Markdown con 6 partes/30 secciones JSON; localizar anexos y duplicidades | Manifiesto canónico, mapa de correspondencias, lista de lagunas | Cada sección tiene ubicación, estado y acción editorial; nada se da por desarrollado solo por existir en JSON |
| 2. Auditoría de afirmaciones | Revisar cifras macro, demografía, energía, agua, agricultura, industria, logística y objetivos | Registro de claims con fuentes primarias y fichas de verificación | 100% de afirmaciones materiales clasificadas; ninguna afirmación crítica sin fuente o etiqueta explícita |
| 3. Auditoría de ingeniería | Recalcular balances; revisar rendimientos, fronteras, pérdidas, escalas, agua, salmueras, hidrógeno, almacenamiento y acoplamientos | Memorias de cálculo, diagramas, fichas técnicas y matriz de madurez | Conservación de masa/energía; supuestos y unidades coherentes; riesgos y límites descritos |
| 4. Modelo económico-financiero | Descomponer inversión, calendario, fuentes, costes, ingresos, ahorros, externalidades y riesgos | Modelo reproducible, escenarios bajo/base/alto, sensibilidad y diccionario de variables | Flujos de caja y financiación conciliados; ROI definido; deuda, ahorro y retorno no se confunden |
| 5. Viabilidad territorial e institucional | Evaluar recursos, cuencas, red, suelo, permisos, competencias, impacto y aceptación social | Matriz territorial, mapa de restricciones, matriz de competencias y ruta de permisos | Cada propuesta tiene ubicación condicionada, organismo competente, restricciones y alternativas |
| 6. Revisión jurídica y regulatoria | Contrastar marco español y europeo vigente, ayudas de Estado, contratación, agua, energía, ambiente, datos y gobernanza | Matriz legal con norma, artículo, fecha, aplicación y asesoría pendiente | No se presenta como vigente una norma derogada ni como competencia una potestad inexistente |
| 7. Edición sustantiva | Reordenar argumentos, resolver contradicciones, reducir redundancia, definir conceptos y fortalecer transiciones | Manuscrito revisado, control de cambios y hoja de estilo | Tesis, evidencia, propuesta y escenario están claramente diferenciados |
| 8. Aparato crítico | Normalizar bibliografía, notas, glosario, tablas, figuras, metodología y anexos | Bibliografía anotada, notas, glosario, fuentes de datos y anexos | Cada referencia respalda la afirmación concreta y puede localizarse |
| 9. Revisión externa | Lectura independiente por perfiles de energía, agua, economía, agroalimentación, derecho, territorio y edición | Informes de revisión y respuesta a observaciones | Observaciones críticas resueltas o aceptadas como limitación explícita |
| 10. Traducción inglesa | Traducir tras congelar el texto español; mantener conceptos, unidades y notas sincronizados | Manuscrito EN, glosario bilingüe y matriz de equivalencias | Revisión lingüística y técnica cruzada; no hay divergencias de cifras |
| 11. Producción editorial | Diseñar interior, cubierta, gráficos, mapas, tablas, accesibilidad y metadatos | PDF de lectura, PDF de imprenta, cubierta y fuentes editables | Tamaño, sangrado, márgenes, fuentes, imágenes, enlaces y paginación verificados |
| 12. Prepublicación | Pruebas impresas/digitales, corrección ortotipográfica, revisión de créditos y derechos | Informe de preflight, galeradas corregidas y checklist legal | Cero errores críticos; ISBN y créditos confirmados por la persona titular |
| 13. Publicación y mantenimiento | Etiquetar edición, archivar fuentes, publicar cambios y erratas | Paquete final, changelog, versión y política de actualización | Artefactos reproducibles y versión identificable; cambios posteriores pasan por revisión |

## Estado tras la consolidación en main\n\nLa arquitectura de seis partes y treinta secciones, las fichas conceptuales, los anexos, los generadores y los controles estructurales están integrados. Esto no cierra las fases de evidencia, ingeniería, modelo financiero, territorio, revisión jurídica, revisión externa ni producción de imprenta. El trabajo operativo vigente se controla en `docs/research/VALIDATION_PLAN.md`.\n\n## Orden de ejecución inmediato

### Bloque A — Estructura (primero)
- Adoptar `docs/architecture/CONTENT_MANIFEST.md` como mapa de correspondencias provisional.
- Inspeccionar íntegramente el manuscrito, los 11 módulos, la especificación JSON, el catálogo y los anexos.
- Resolver las duplicidades de gobernanza/Fondo de Bienes Productivos (Markdown 1.3 frente a JSON 1.3–1.4).
- Decidir si Parte VI será un anexo editorial real del manuscrito o un bloque de apéndices generado desde JSON.
- Mantener separados los conceptos de parte, módulo, sección, anexo y ficha técnica.
- Investigar el origen de la numeración discontinua del catálogo. No crear una instalación 19 sin localizar la ficha original.

### Bloque B — Evidencia (segundo)
- Auditar primero los datos de línea base y los objetivos cuantitativos que condicionan el resto del libro.
- Priorizar INE, Eurostat, Banco de España, AIReF, IGAE, MITECO, REE, CNMC, CORES, MAPA, AEMET, organismos de cuenca, Comisión Europea, JRC, IEA e IRENA, según el dato.
- Registrar fecha de consulta y año estadístico. No mezclar años, perímetros ni unidades.
- Diferenciar dato observado, proyección oficial, estimación propia, objetivo político y escenario hipotético.

### Bloque C — Modelos y propuestas (tercero)
- Rehacer el ejemplo de 100 MWh con fronteras de sistema explícitas y sin contabilizar energía recuperada como energía primaria adicional.
- Separar capacidad de potencia (GW), energía (GWh/TWh), producción anual y capacidad de almacenamiento.
- Revisar la plausibilidad física, territorial y económica de las metas de agua, hidrógeno, bombeo y dependencia energética.
- Recalcular el presupuesto de 380.000 M€, su calendario y su mezcla de financiación; no tratar el ROI agregado como demostrado.
- Convertir las plantas del catálogo en fichas con escala, insumos, producto, madurez, permisos, coste, riesgos y evidencia.

### Bloque D — Edición y publicación (último)
- Congelar el índice y el contenido español antes de traducir.
- No regenerar el PDF de imprenta hasta cerrar estructura, texto y especificación.
- Verificar el PDF binario y la cubierta con herramientas de preflight; el hecho de que un archivo exista en GitHub no demuestra que esté listo para imprenta.
- Confirmar nombre de autoría, editorial, ISBN, licencias, imágenes y derechos con la persona responsable.
- Publicar solo tras superar todas las puertas de aceptación.

## Registro de estados

Usar estos estados de manera consistente:

- `no_revisado`: todavía no examinado.
- `en_revision`: revisión en curso.
- `verificado`: evidencia y método suficientes.
- `corregido`: el original era incorrecto y se ha sustituido con justificación.
- `hipotesis`: propuesta o supuesto explícito no presentado como hecho.
- `limitado`: válido solo bajo condiciones descritas.
- `retirado`: se elimina por falta de soporte o inviabilidad.
- `bloqueado`: depende de una decisión, fuente o permiso externo.

## Riesgos de cierre

- **Confundir ambición con viabilidad:** el horizonte 2045 no exime de demostrar costes, recursos, permisos y aceptación.
- **Falsa precisión:** los intervalos y escenarios son preferibles a cifras puntuales sin método.
- **Doble contabilización:** evitar sumar ahorros, ingresos, externalidades y retornos que se solapan.
- **Desfase temporal:** las cifras de 2024–2026 deben etiquetarse con su año exacto y no presentarse como una única línea base homogénea.
- **Dependencia de tecnologías emergentes:** los proyectos piloto deben permanecer condicionados a resultados de demostración.
- **Riesgo legal e institucional:** una fundación, fondo o ventanilla propuesta no adquiere potestades públicas por aparecer en el libro.
- **Riesgo editorial:** metadatos, autoría, ISBN y PDF no se consideran validados hasta confirmación expresa y prueba técnica.

## Definición de «libro listo»

El libro estará listo cuando el índice y el manuscrito estén sincronizados; todas las afirmaciones materiales tengan estado y trazabilidad; los balances y modelos sean reproducibles; las propuestas estén sometidas a límites técnicos, económicos, territoriales y jurídicos; las revisiones externas estén respondidas; la traducción esté alineada; y los archivos finales superen preflight editorial y de imprenta. La ausencia de errores detectados no equivale por sí sola a una certificación científica.
