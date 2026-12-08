# Primera auditoría factual y de balances — ESPAÑA 2045

**Fecha de corte documental:** 8 de diciembre de 2026.  
**Alcance:** primera tanda de línea base macroeconómica, datos nacionales y revisión del ejemplo energético de 100 MWh.  
**Estado:** verificación parcial; no constituye una auditoría completa ni certificación externa.

## 1. Datos oficiales localizados

### Población
El INE sitúa la población residente en **49.935.642 habitantes a 1 de octubre de 2026**, con carácter provisional. El intervalo 48,6–49,0 millones del manuscrito describe una etapa anterior y no sirve como línea base de 2026. La cifra debe citarse con fecha, serie y condición provisional.

Fuente: INE, Estadística Continua de Población, 3T 2026: https://ine.es/dyngs/Prensa/ECP3T26.htm

### Deuda pública
El Banco de España publica un avance mensual del **100,3% del PIB en septiembre de 2026**, con deuda PDE de 1.767 miles de millones de euros. Es una ratio mensual estimada y sujeta a revisión; no debe confundirse con el cierre anual definitivo. El Banco de España explica que, fuera de los cierres trimestrales, el PIB se estima mediante ponderaciones y que los datos mensuales pueden revisarse.

Fuente: Banco de España, 17-11-2026: https://www.bde.es/wbe/es/noticias-eventos/actualidad-banco-espana/deuda-aapp-septiembre26.html

### Investigación y desarrollo
El INE informa de **23.931 millones de euros de gasto interno en I+D en 2024**, equivalente al **1,50% del PIB**. La nota de prensa indica que los datos son definitivos.

Fuente: INE, Estadística sobre Actividades de I+D, año 2024: https://www.ine.es/dyngs/Prensa/es/IMASD2024.htm

### Dependencia energética
Eurostat define la dependencia energética como importaciones netas (importaciones menos exportaciones) divididas por energía bruta disponible. Para España, el indicador publicado para 2024 es **69%**. La formulación del manuscrito «energía primaria importada» debe sustituirse por la definición exacta del indicador, evitando confundir energía primaria, energía final y dependencia energética estadística.

Fuentes:
- Dataset Eurostat nrg_ind_id: https://ec.europa.eu/eurostat/databrowser/product/view/nrg_ind_id
- Eurostat, Key figures on Europe 2026: https://ec.europa.eu/eurostat/documents/15216629/23964567/KS-01-26-035-EN-N.pdf/f922271a-da8c-3d8e-30a0-daa5843b6a75

### Aridez y desertificación
MITECO distingue la extensión de zonas áridas, semiáridas y subhúmedas secas —aproximadamente el 74,05% del territorio— de la superficie con riesgo alto o muy alto. La Estrategia Nacional señala que ese riesgo alto o muy alto afecta al 24% de la extensión anterior. Por tanto, escribir que «más del 70% del territorio está en riesgo de desertificación» confunde aridez con nivel de riesgo y debe corregirse.

Fuentes:
- MITECO, La desertificación en España: https://www.miteco.gob.es/es/biodiversidad/temas/desertificacion-restauracion/lucha-contra-la-desertificacion/lch_espana.html
- MITECO, Estrategia Nacional de Lucha contra la Desertificación (2022): https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/temas/desertificacion-restauracion/estrategia_nacional_lucha_desertificacion_web_2022_tcm30-542085.pdf

## 2. Revisión del balance energético de 100 MWh

El ejemplo del manuscrito asigna 40 MWh de entrada al bombeo y afirma que 50.000 m³ elevados 200 m generan 31,2 MWh al turbinar con un rendimiento del 78%.

La energía potencial gravitatoria almacenada es:

\[
E = \rho g h V
\]

Con densidad de agua de 1.000 kg/m³, gravedad de 9,81 m/s², altura de 200 m y volumen de 50.000 m³:

- Energía potencial teórica: **27,25 MWh**.
- Energía eléctrica de salida con turbina al 78%: **21,26 MWh**, aproximadamente 21,3 MWh.
- Eficiencia de bombeo implícita si 40 MWh eléctricos elevan ese volumen: 27,25 / 40 = **68,1%**.
- Rendimiento de ida y vuelta implícito: 21,26 / 40 = **53,2%**, antes de auxiliares adicionales no incluidos.

El valor 31,2 MWh equivale al 78% de los 40 MWh de entrada, pero ignora que la energía potencial hidráulica calculada para ese volumen y desnivel es solo 27,25 MWh. No es físicamente compatible con los parámetros de volumen y altura declarados.

### Balance revisado (manteniendo los supuestos originales)

| Rama | Entrada eléctrica | Producto/servicio | Resultado |
|---|---:|---|---:|
| Ósmosis inversa | 30 MWh | Agua dulce, suponiendo 3 kWh/m³ | 10.000 m³ |
| Bombeo reversible | 40 MWh | Agua elevada: 50.000 m³ a 200 m; electricidad recuperada | ~21,3 MWh eléctricos |
| Electrólisis | 30 MWh | Hidrógeno a 52 kWh/kg | ~577 kg H₂; ~19,2 MWh LHV |
| Oxígeno | Subproducto estequiométrico del H₂ | Oxígeno teórico | ~4,6 t O₂ |

No debe presentarse el consumo de desalación como si fuese energía recuperada ni sumar metros cúbicos de agua con MWh. La tabla distingue el servicio hídrico de los vectores energéticos. Las pérdidas de conversión de bombeo y electrólisis, y el consumo de desalación como proceso, deben explicarse en partidas separadas.

## 3. Ferrocarril de mercancías: año de referencia y unidad modal

El Observatorio del Transporte y la Logística en España (OTLE) ofrece una serie de cuotas modales del transporte terrestre de mercancías medida en toneladas-kilómetro. En su informe anual 2024, el gráfico de 2023 sitúa la cuota del ferrocarril en **2,8%** y la carretera en 97,2%. La comparación internacional basada en los últimos datos disponibles para 2022 presenta una cuota ferroviaria de **4% en España** frente a 17% en la UE-27. Por tanto, el 4% del manuscrito puede corresponder a 2022, pero no debe presentarse como una línea base sin año.

El Observatorio del Ferrocarril en España 2024 registra 21,65 millones de toneladas netas y 9.114 millones de toneladas-kilómetro. Son magnitudes de actividad, no una cuota modal por sí mismas. El objetivo del 20% debe definir expresamente el denominador, el perímetro (terrestre, nacional/internacional) y la unidad (preferentemente toneladas-kilómetro).

Fuentes:
- OTLE, Informe anual 2024: https://cdn.transportes.gob.es/portal-web-otle/media/document/informe_anual_2024_%28abril_2025%29.pdf
- Ministerio de Transportes, Observatorio del Ferrocarril en España 2024: https://cdn.transportes.gob.es/portal-web-transportes/ferroviario/observatorio/ofe_2024.pdf

## 4. Agua: separar desalación, regeneración y suministro

MITECO comunicó en octubre de 2024 que en España se reutilizan aproximadamente **400 hm³/año** de agua regenerada. La cifra es un dato de contexto institucional, pero el objetivo de >3.500 hm³/año del manuscrito suma desalación y regeneración y necesita separar ambos flujos. No se debe sumar capacidad instalada a producción real ni confundir agua tratada, agua regenerada efectivamente utilizada y agua desalada entregada.

El INE registra para 2024 un suministro de 4.267 hm³ a las redes públicas de abastecimiento urbano; ese volumen no equivale al consumo total nacional de agua ni al volumen disponible para agricultura e industria. Sirve como referencia de escala, no como denominador directo del objetivo.

Fuentes:
- MITECO, marco nacional de reutilización: https://www.miteco.gob.es/es/agua/temas/concesiones-y-autorizaciones/reutilizacion-aguas-depuradas/reutilizacion-del-agua-en-el-ambito-nacional.html
- MITECO, nota de aprobación del RD 1085/2024 y reutilización anual: https://www.miteco.gob.es/es/prensa/ultimas-noticias/2024/octubre/aprobado-el-real-decreto-de-reutilizacion-de-las-aguas/jcr%3Acontent/root/container/container-main/container-content/press_release_form.html
- INE, suministro y saneamiento del agua 2024: https://www.ine.es/dyngs/Prensa/ESSA2024.htm

## 5. Cifras que no se consideran verificadas

- Productividad relativa 90–93% de la Eurozona: falta definir el indicador y la base de comparación.
- Producción combinada de agua desalinizada y regenerada >3.500 hm³/año: requiere desglose de desalación, reutilización, capacidad y producción efectiva.
- Inversión agregada de 380.000 M€: la suma de las seis partidas y su media anual son aritméticamente coherentes, pero no existe todavía un modelo bottom-up que demuestre la necesidad y viabilidad de esa inversión.
- ROI sectoriales y multiplicador agregado: requieren modelo reproducible, tasa de descuento, contrafactual y control de doble contabilización.
- Cuota ferroviaria de mercancías del 4%: requiere denominador y perímetro estadístico comparables.

## 6. Decisiones editoriales recomendadas

1. Fijar fecha de corte para cada dato y no usar una sola etiqueta «2024–2026» como si todos los indicadores fueran simultáneos.
2. Mantener la línea base y los objetivos 2030/2035/2045 en columnas separadas.
3. Insertar notas de fuente junto a cada tabla y un registro de claims enlazado desde los capítulos.
4. Corregir el balance de bombeo antes de maquetar una nueva edición.
5. No tocar aún los objetivos de inversión, deuda o agua: primero construir modelos que permitan aceptarlos, revisarlos o retirarlos con evidencia.
