# Manifiesto de contenido y correspondencias — ESPAÑA 2045

**Estado:** correspondencia preliminar completada; requiere decisión editorial antes de reorganizar o renumerar el manuscrito. Ver `docs/audit/STRUCTURE_CONTENT_GAP_ANALYSIS.md` para el análisis de cobertura.  
**Fuente estructural A:** `ESPANA_2045_LIBRO_COMPLETO.md` y `modulos/00_INDICE_Y_ARQUITECTURA.md` (5 partes, 11 módulos).  
**Fuente estructural B:** `ESPANA_2045_spec_maquetacion.json` (6 partes, 30 entradas narrativas).  
**Regla:** las 30 entradas del JSON son secciones de maquetación; no deben llamarse 30 módulos.

## Diagnóstico de arquitectura

La discrepancia no es un simple error de recuento. Los dos artefactos representan granularidades distintas:

- Markdown: 5 partes y 11 módulos relativamente amplios.
- JSON: 6 partes y 30 secciones, con separación más fina de contenidos y seis anexos.
- Catálogo técnico: documento autónomo con 18 IDs de instalaciones, numeración heredada no consecutiva.
- PDF: artefacto de salida; no es fuente maestra del contenido.

No se debe forzar una equivalencia 1:1. El manifiesto registra agrupaciones y lagunas para que el editor decida si ampliar módulos, crear módulos nuevos o mantener secciones internas.

## Estructura JSON actual: 6 partes / 30 secciones

### Parte I — El tablero del poder y la gobernanza (4)
1. 1.1 Diagnóstico estructural de España hacia 2045
2. 1.2 Los tres vectores de poder y su coalición funcional
3. 1.3 Blindaje institucional y Fundación Nacional
4. 1.4 Fondo de Bienes Productivos de la Nación

### Parte II — Ciclo físico: sol, agua, aire, hidrógeno y reúso (9)
5. 2.1 Termodinámica y equilibrio energético del ciclo en cascada
6. 2.2 Catálogo de plantas generadoras y nuevas instalaciones
7. 2.3 Puntos estratégicos donde ubicar las plantas generadoras
8. 2.4 Innovaciones y nuevos tipos de plantas generadoras
9. 2.5 Hidrógeno verde y derivados: producción, almacenamiento y exportación
10. 2.6 Potabilización y desalinización de agua
11. 2.7 Bombeo inteligente y almacenamiento hidráulico
12. 2.8 Baterías de nueva generación y almacenamiento multicapa
13. 2.9 Equilibrio de energías y no tirar nada

### Parte III — Soberanía alimentaria, territorial y logística (3)
14. 3.1 Soberanía agroalimentaria y relevo generacional
15. 3.2 Pesca, acuicultura y economía azul
16. 3.3 Logística intermodal, puertos y Banco Nacional de Despensa

### Parte IV — Macroeconomía, hacienda y financiación de la transición (4)
17. 4.1 Auditoría de Gasto Base Cero y saneamiento institucional
18. 4.2 Fondos europeos, coinversión y capital paciente
19. 4.3 Modelo financiero a 20 años (2026–2045)
20. 4.4 Cuadro de Mando Nacional: metas SMART (2030, 2035, 2045)

### Parte V — Hoja de ruta, riesgos y manifiesto final (4)
21. 5.1 Hoja de ruta por fases (2026–2045)
22. 5.2 Matriz de riesgos estructurales y planes de contingencia
23. 5.3 Gobernanza ante crisis y reglas de continuidad
24. 5.4 Manifiesto final: la técnica al servicio de la vida material

### Parte VI — Anexos y fuentes (6)
25. A. Fuentes oficiales de referencia
26. B. Glosario de términos clave
27. C. Metodología de cálculo de balances energéticos
28. D. Checklist de implementación por actor
29. E. Marco legal y normativo aplicable
30. F. Preguntas frecuentes (FAQ)

## Correspondencia con los 11 módulos Markdown

| Parte | Módulos Markdown existentes | Secciones JSON relacionadas | Acción editorial |
|---|---|---|---|
| I | 1.1 Diagnóstico; 1.2 Tres arquetipos; 1.3 Blindaje institucional y bienes productivos | 1.1–1.4 | Resolver solapamiento: el módulo 1.3 ya incluye el Fondo de Bienes Productivos, mientras JSON lo separa como 1.4. No duplicar; decidir si se divide o se mantiene como subsección |
| II | 2.1 Ciclo físico en cascada; 2.2 Límites, eficiencia y zonificación; catálogo técnico independiente | 2.1–2.9 | Desagregar el contenido de agua, bombeo, H₂, almacenamiento, zonificación e innovaciones. Comprobar si cada sección tiene texto desarrollado o solo ficha/fragmento |
| III | 3.1 Soberanía agroalimentaria; 3.2 Logística y Banco de Despensa | 3.1–3.3 | La pesca/acuicultura/economía azul aparece integrada en el módulo agroalimentario; valorar sección propia y evitar repetición con el catálogo de plantas |
| IV | 4.1 Hacienda y auditoría base cero; 4.2 Modelo financiero a 20 años | 4.1–4.4 | Separar financiación, fondos europeos, coinversión, modelo financiero y cuadro SMART; evitar repetir la misma cifra en distintos capítulos |
| V | 5.1 Matriz de riesgos; 5.2 Hoja de ruta y manifiesto | 5.1–5.4 | El orden del JSON pone hoja de ruta antes de riesgos; valorar reordenación narrativa. Gobernanza de crisis requiere contenido explícito y no solo referencias |
| VI | No existe módulo equivalente identificado en el índice Markdown | A–F | Crear anexos editoriales explícitos o mantenerlos como apéndices generados. Deben aparecer en el índice del libro y en la bibliografía final |

## Elementos que requieren resolución

### 1. Parte I: duplicidad 1.3 / 1.4
El módulo Markdown 1.3 desarrolla tanto la Fundación Nacional como el Fondo de Bienes Productivos. El JSON presenta el Fondo como sección separada 1.4. La decisión preferente es conservar la granularidad editorial del JSON si existe contenido suficiente, extrayendo el Fondo a un módulo/sección autónomo y evitando repetirlo en 1.3.

### 2. Parte II: secciones con riesgo de solapamiento
El JSON separa nueve temas mientras Markdown ofrece dos módulos amplios y un catálogo autónomo. Hay que determinar, mediante comparación textual, qué contenido está desarrollado, cuál es solo un resumen y cuál se repite. No convertir automáticamente cada ficha de planta en un capítulo.

### 3. Parte III: economía azul
El JSON distingue pesca, acuicultura y economía azul; el módulo Markdown 3.1 las integra con agroalimentación y forestal. Confirmar si hay suficiente contenido técnico y económico para una sección autónoma.

### 4. Parte IV: separar fuentes de financiación y resultados
El JSON divide auditoría, fondos/coinversión, modelo financiero y cuadro SMART. El manuscrito agrupa dos módulos. Debe haber un modelo financiero único y un cuadro de mando coherente, no cifras paralelas sin reconciliar.

### 5. Parte V: hoja de ruta y gobernanza de crisis
La hoja de ruta actual contiene metas cuantitativas y propuestas institucionales. La sección de gobernanza ante crisis del JSON debe desarrollarse y conectarse con la matriz de riesgos. Orden narrativo recomendado: diagnóstico de riesgos → gobernanza/contingencias → hoja de ruta → manifiesto, salvo decisión editorial distinta.

### 6. Parte VI: anexos
El JSON contiene fuentes, glosario, metodología, checklist, marco legal y FAQ. El manuscrito modular no los enumera como parte independiente. Deben integrarse como anexos reales con referencias cruzadas y bibliografía, o excluirse de la estructura final si son contenido duplicado/incompleto.

## Metadatos de maquetación detectados (no modificar sin validación)

- El JSON declara `autora: "Yago Suyoka"`; el campo y su forma gramatical requieren confirmación del titular. No se ha modificado.
- Editorial declarada: `NAIRA STUDIO LTD`; confirmar denominación legal exacta y si debe figurar como sello/editorial.
- ISBN: marcador `<PLACEHOLDER>`; no es publicable.
- Formato declarado: 152,4 × 228,6 mm (6 × 9 pulgadas), sangrado 3 mm, márgenes interior 20 mm, exterior 15 mm, superior 18 mm e inferior 20 mm.
- Tipografía declarada: Times-Roman 10 pt, interlineado 1,5, títulos Times-Bold 20 pt. Debe probarse visualmente y con el motor real de maquetación.
- La clave JSON `poemas` parece reutilizada para secciones de prosa técnica. No renombrarla hasta verificar el contrato del generador de libros.

## Catálogo de instalaciones: 18 entradas

Los IDs enumerados son: 01, 02, 03, 04, 05, 06, 08, 10, 12, 17, 23, 24, 26, 28, 29, 31, 33 y 36.

La secuencia discontinua puede ser herencia de un catálogo mayor. No implica por sí sola que falte una planta 19. El número 19 del texto previo era un recuento de entradas, no un ID. Mantener 18 hasta recuperar la fuente original DocTecnicos 01–57 y comprobar si hay tipos omitidos.

## Próxima revisión obligatoria

- [x] Extraer y comparar la estructura del manuscrito, los 11 módulos y las 30 entradas JSON; consultar análisis de cobertura.
- [x] Identificar solapamientos y lagunas estructurales preliminares; falta revisión semántica y detección de duplicados párrafo a párrafo.
- [ ] Asignar IDs estables a partes, secciones, anexos y fichas técnicas.
- [ ] Decidir el índice editorial canónico y actualizar README/índice/manuscrito/JSON de forma coordinada.
- [ ] Añadir validación automática de correspondencia entre manifiesto y JSON.
- [ ] No regenerar ni sustituir los PDF hasta cerrar esta fase.
