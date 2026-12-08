# PROMPT PARA GPT — Expansión del Catálogo de Plantas Generadoras (España 2045)

## Contexto
Estoy redactando el Libro Blanco Nacional "España 2045: Soberanía Material, Arquitectura del Poder y Transición Estrategica", basado en la metodología de Galicia 2045 – Terra Eterna (DocTecnicos, cuadernos 01–57).

La arquitectura actualmente versionada en el repositorio contiene 5 partes y 11 módulos (véase `modulos/00_INDICE_Y_ARQUITECTURA.md`). La Parte II cubre el ciclo físico sol–agua–aire–hidrógeno–reúso. Dentro de ella, el módulo "Catálogo de plantas generadoras y tipos de instalaciones" necesita ser expandido: actualmente lista 18 tipos de plantas con entradas/salidas breves, pero cada una requiere una ficha técnica detallada, estilo "cuaderno técnico" (técnico pero accesible a no científicos), con:

1. Función y propósito
2. Entradas y salidas (flujos de materia/energía)
3. Destino del producto (¿dónde va cada salida?)
4. Puntos estratégicos de ubicación en España (regiones, puertos, comarcas)
5. Innovación asociada (qué lo diferencia de lo convencional)
6. Estado de madurez (Comercial / Piloto / Demostración / Investigación)
7. Fundamentos físicos explicados (fórmulas sencillas, sin solo ecuaciones)
8. "No tirar nada" (subproductos, sinergias con otras plantas del catálogo)
9. Casos concretos en España (dónde se podría instalar primero)
10. Estudios necesarios (qué falta por validar)
11. Indicadores (KPI)
12. Estimación económica (orden de magnitud, ilustrativa)
13. Referencias sugeridas

## Tarea
Para CADA una de las 18 instalaciones listadas a continuación, escribe una ficha completa siguiendo la estructura de "Cuaderno técnico" de Galicia 2045 (título, estado, relacionado con, público, secciones numeradas del 0 al 11, analogía de inicio, diagrama de proceso en código ASCII, tabla de sinergias "no tirar nada", indicadores KPI, referencias).

Las 18 instalaciones enumeradas son:
01 Planta Electrolizadora de H₂ Verde
02 Planta de Potabilización y Desalinización (OI + UV + ERD)
03 Planta de Biomasa y Astillas (Agroforestería)
04 Granja de Acuicultura y Criadero
05 Astillero de Plataformas Flotantes y Base Offshore
06 Centro de Control de Microred + Banco de Baterías
08 Planta de Nueva Industria (Acero Verde, Amoníaco, Bioplásticos, Sales/Cal)
10 Pozo Vertical / Mina Reutilizada (Minería Vertical)
12 Biorrefinería de Algas y Captura de CO₂
17 Estación de Repostaje H₂ y Puerto H₂
23 Planta PRO (Energía Azul) en Ría + Extracción de Minerales
24 FPV (Solar Flotante), Agrivoltaica y WEC (Oleaje) + Desalinización
26 Gasificador + CHP + Captura de CO₂ + Red de Calor
28 Potenciación Eléctrica y Estabilización de Red
29 H₂ Constante (Colchón de Almacenamiento Corto Plazo)
31 Baterías de Nueva Generación (Hierro-Aire, Flujo, Gravedad, Aire Comprimido)
33 Bombeo Inteligente e Hidráulica de Precisión
36 Microgeneración Descentralizada

## Reglas de estilo
- Lenguaje español, técnico pero accesible (explica desde cero, analogías de cocina/hogar permitidas).
- Nada se tira: cada salida de una planta es entrada de otra (citar las referencias cruzadas entre plantas, ej. O₂ del 01 va al 04 y 02).
- Respeto termodinámico: no crear energía de la nada; el H₂ y el almacenamiento son formas de guardar/mover energía renovable, no fuentes.
- Incluir fórmulas sencillas donde apliquen (E = m·g·h, P = ρ·g·Q·H/η, LCOH, etc.) explicadas texto a texto.
- Cada ficha debe ser lo suficientemente larga como para ocupar 1–2 páginas del libro impreso (trim 6×9 in).
- Al final, incluir un resumen tabular de las 18 instalaciones con: #, Planta, Tipo, Madurez, Punto estratégico clave.

## Salida esperada
Un documento Markdown estructurado, listo para ser convertido al JSON spec de U3_book_layout (make_book.py) y maquetado a PDF de imprenta.
