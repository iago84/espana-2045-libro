# Análisis de cobertura y lagunas — estructura 5/11 frente a 6/30

**Fecha:** 8 de diciembre de 2026.  
**Estado:** análisis comparativo automatizado preliminar, seguido de clasificación editorial manual.  
**Alcance:** manuscrito completo Markdown, especificación JSON y catálogo independiente.

## 1. Resultado cuantitativo

| Artefacto | Tamaño | Estructura | Texto aproximado |
|---|---:|---|---:|
| `ESPANA_2045_LIBRO_COMPLETO.md` | 48.760 caracteres | 5 partes / 11 módulos | 6.973 palabras |
| `ESPANA_2045_spec_maquetacion.json` | 51.826 caracteres | 6 partes / 30 entradas | 6.691 palabras |
| Parte VI del JSON | dentro del JSON | 6 anexos | 1.062 palabras |
| Catálogo técnico | archivo independiente | 18 fichas/instalaciones | Debe contabilizarse aparte |

Los recuentos de palabras son aproximados y dependen de cómo se traten tablas, fórmulas, símbolos y tokens técnicos. La similitud textual se ha utilizado solo como ayuda para localizar correspondencias; no demuestra equivalencia semántica ni cobertura completa.

**Conclusión:** el JSON no es únicamente un índice vacío. Contiene 30 bloques narrativos relativamente breves, mientras el Markdown concentra el contenido ampliado en 11 módulos. Ambos tienen una extensión global similar, pero su granularidad y distribución no coinciden.

## 2. Correspondencia de contenido y acción

| Sección JSON | Fuente ampliada más probable | Estado editorial | Acción |
|---|---|---|---|
| 1.1 Diagnóstico | Módulo 1.1 | Correspondencia clara | Mantener y actualizar datos |
| 1.2 Vectores de poder | Módulo 1.2 | Correspondencia clara, con diferencias de énfasis | Unificar terminología y escenarios |
| 1.3 Blindaje institucional | Módulo 1.3 | Correspondencia clara | Delimitar funciones de Fundación y Fondo |
| 1.4 Fondo de Bienes Productivos | Módulo 1.3 | Solapamiento/duplicidad | Extraer una sección propia o integrarla en 1.3; no repetir |
| 2.1 Equilibrio energético | Módulo 2.1 | Correspondencia clara | Recalcular el balance de 100 MWh |
| 2.2 Catálogo de plantas | Catálogo técnico independiente | Correspondencia parcial | Referenciar fichas; no duplicar las 18 fichas en el cuerpo |
| 2.3 Ubicación estratégica | Módulo 2.2 | Correspondencia parcial | Ampliar zonificación con datos de recurso, demanda y restricciones |
| 2.4 Innovaciones | Módulos 2.1/2.2 y catálogo | Disperso | Reagrupar por familias tecnológicas y madurez |
| 2.5 Hidrógeno y derivados | Módulo 2.1 y catálogo | Cobertura dispersa | Crear sección completa con producción, agua, compresión, almacenamiento, usos y coste |
| 2.6 Desalinización | Módulo 2.2 y catálogo | Cobertura parcial | Separar SWRO, pre/postratamiento, ERD, salmuera y coste |
| 2.7 Bombeo | Módulo 2.1 y catálogo | Cobertura parcial | Desarrollar balances de potencia, energía, altura y pérdidas |
| 2.8 Almacenamiento multicapa | Catálogo y Módulo 2.1 | Cobertura parcial | Separar baterías de flujo, hierro-aire, gravedad, aire comprimido y bombeo |
| 2.9 Equilibrio y circularidad | Módulo 2.1 | Correspondencia parcial | Convertir «no tirar nada» en balances de masa/energía y casos demostrables |
| 3.1 Agroalimentación | Módulo 3.1 | Correspondencia clara | Reforzar línea base agraria y métricas |
| 3.2 Pesca y economía azul | Módulo 3.1 y catálogo | Sección JSON muy breve e integrada en otro módulo | Decidir si merece sección propia; desarrollar economía y límites ecológicos |
| 3.3 Logística y despensa | Módulo 3.2 | Correspondencia clara | Actualizar datos de cuota modal, puertos, frío y logística |
| 4.1 Auditoría base cero | Módulo 4.1 | Correspondencia clara | Definir perímetro y partidas realmente reasignables |
| 4.2 Fondos y coinversión | Módulo 4.1 | Correspondencia parcial | Separar subvención, deuda, capital, garantías y contingencias fiscales |
| 4.3 Modelo financiero | Módulo 4.2 | Correspondencia clara | Construir modelo bottom-up |
| 4.4 Cuadro SMART | Módulo 4.2 | Correspondencia clara | Definir fórmulas, fuentes, línea base y responsable de cada KPI |
| 5.1 Hoja de ruta | Módulo 5.2 | Correspondencia clara | Mantener hitos, condicionados a evidencia y permisos |
| 5.2 Matriz de riesgos | Módulo 5.1 | Correspondencia clara | Añadir probabilidad, impacto, propietario, disparador y coste |
| 5.3 Gobernanza de crisis | No hay sección Markdown equivalente identificada | Laguna potencial | Desarrollar un protocolo de crisis o retirar la sección del índice |
| 5.4 Manifiesto final | Módulo 5.2 | Correspondencia parcial | Conservar el tono, reducir afirmaciones de superioridad no demostradas |
| A. Fuentes oficiales | Solo bloque JSON | Anexo incompleto como bibliografía editorial | Crear bibliografía verificable con referencia completa y enlace |
| B. Glosario | Solo bloque JSON | Anexo breve | Ampliar siglas, unidades, conceptos y definiciones operativas |
| C. Metodología de balances | JSON y Módulo 2.1 | Correspondencia parcial | Convertir en memoria reproducible con fórmulas, supuestos y datos |
| D. Checklist por actor | Solo bloque JSON | Anexo operativo breve | Añadir responsable, plazo, coste, dependencia y evidencia de cierre |
| E. Marco legal | Solo bloque JSON y referencias dispersas | Anexo insuficiente | Crear matriz normativa vigente y revisión jurídica |
| F. FAQ | Solo bloque JSON | Anexo breve | Reescribir tras cerrar el contenido, para responder dudas reales y no duplicar capítulos |

## 3. Decisiones editoriales recomendadas

### 3.1 Adoptar 6 partes / 30 secciones como estructura de publicación
La arquitectura JSON es más granular y contempla anexos explícitos. Se recomienda usarla como **estructura de secciones**, no como 30 módulos independientes. Los 11 módulos Markdown pueden seguir siendo unidades de trabajo y fuente de contenido ampliado.

### 3.2 Mantener una fuente maestra en Markdown
El manuscrito maestro debe contener el texto editorial completo, con encabezados de sección estables. El JSON debe generarse o mantenerse como salida de maquetación derivada. No debe convertirse en la fuente de verdad del contenido.

### 3.3 Integrar el catálogo como anexo técnico referenciado
El catálogo de 18 instalaciones no debe interrumpir la lectura estratégica. El cuerpo del libro explicará arquitectura, prioridades y casos representativos; las fichas detalladas pasarán a un anexo técnico con referencias cruzadas.

### 3.4 Resolver el solapamiento de gobernanza
El módulo Markdown 1.3 contiene Fundación y Fondo. La estructura final debe separar la Fundación (gobernanza, auditoría, datos) del Fondo (activos, mandato, capital, dividendos, riesgos y control democrático), sin duplicar texto.

### 3.5 Desarrollar las lagunas reales
Prioridad de desarrollo: 5.3 gobernanza de crisis; anexos A, B, D y E; detalle de agua, hidrógeno y almacenamiento; y economía azul. El contenido existente debe preservarse antes de reescribir.

## 4. Extensión y posicionamiento editorial

El manuscrito actual ronda las 7.000 palabras. Esa extensión puede funcionar como informe ejecutivo o libro blanco breve, pero es reducida para un libro técnico de referencia que pretenda cubrir en profundidad seis dominios estratégicos y 18 familias de instalaciones.

No se recomienda inflar el texto por alcanzar una cifra arbitraria. Antes de ampliar, se debe decidir si el producto final será:
- un **libro blanco ejecutivo** conciso, con anexos técnicos extensos; o
- un **libro técnico de referencia**, con capítulos desarrollados, casos, gráficos, bibliografía y anexos reproducibles.

La decisión afecta a paginación, presupuesto de edición, diseño, distribución y expectativas del lector. Hasta decidirlo, el equipo debe centrarse en la calidad y completitud, no en rellenar páginas.

## 5. Próximo trabajo de sincronización

1. Crear un índice canónico de 6 partes / 30 secciones con IDs estables.
2. Reestructurar el manuscrito completo conservando íntegros los 11 módulos y el catálogo.
3. Trasladar el catálogo a un anexo técnico y enlazarlo desde 2.2.
4. Redactar las lagunas identificadas solo después de cerrar las auditorías técnicas y factuales.
5. Generar el JSON desde el manuscrito ya sincronizado o validar automáticamente su correspondencia.
6. Regenerar el PDF solo cuando se cierre el texto y la especificación.
