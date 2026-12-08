# SCI-01 — Auditoría de afirmaciones materiales

**Fecha de corte:** 8 de diciembre de 2026  
**Rama:** `research/espana-2045-validation-v1`  
**Estado:** auditoría documental de primera pasada; no equivale a certificación científica integral.

## 1. Alcance y método

Se ha contrastado el registro `technical/reviews/CLAIMS_REGISTER.md`, el manuscrito compilado (`ESPANA_2045_LIBRO_COMPLETO.md`), los capítulos temáticos y las fichas técnicas. El manuscrito compilado contiene aproximadamente 19.169 palabras, 767 apariciones numéricas detectables y 54 URLs. Estas cifras son un inventario automatizado de tokens, no 767 afirmaciones independientes: deben desduplicarse semánticamente y rastrearse hasta su origen.

El registro previo contiene afirmaciones agrupadas por macroeconomía, energía/agua, finanzas, transporte y tecnología. No demuestra todavía cobertura exhaustiva de todas las afirmaciones materiales del texto. Por tanto, este informe no declara cerrado SCI-01.

## 2. Hallazgos confirmados en esta pasada

| ID | Afirmación | Resultado | Tratamiento |
|---|---|---|---|
| SCI-001 | PIB nominal 2025: 1.690.012 M€ | Confirmado como estimación de avance del INE, publicada el 18-09-2026 | Mantener con etiqueta «avance» y año de referencia |
| SCI-002 | 19.000 M€/año como media de 380.000 M€ en 20 años | Aritméticamente correcto; no es senda anual ni financiación asegurada | Presentar solo como media simple |
| SCI-003 | 19.000 M€ equivalen al 1,124% del PIB nominal 2025 | Cálculo correcto usando 1.690.012 M€ como denominador | Identificarlo como comparación de escala, no como ratio anual constante |
| SCI-004 | Cuota ferroviaria española de mercancías 2,8% en 2023 | No coincide con el informe OTLE/OFE 2024 consultado: el documento indica 3,2% en 2024 y 3,4% en 2023 | Sustituir línea base por serie año-etiquetada; no mezclar con cuota UE |
| SCI-005 | Reutilización de agua en España ≈400 hm³/año | MITECO comunica esa magnitud como reutilización actual | No sumar automáticamente a desalación ni tratarla como capacidad instalada |
| SCI-006 | PIB 2025 usado para comparar inversión | El INE revisó la serie y publica 1.690.012 M€ a precios corrientes, estimación de avance | Reconciliar todos los documentos que usen valores anteriores |
| SCI-007 | Objetivo combinado de >3.500 hm³/año de agua desalada y regenerada | No validado; mezcla potencialmente producción, capacidad y reutilización efectiva | Separar desalación, regeneración, pérdidas, usos y disponibilidad |
| SCI-008 | Inversión nacional de 380.000 M€ | La suma de los seis ejes es correcta; no hay cartera bottom-up ni precios definidos | Hipótesis de envolvente, no presupuesto validado |
| SCI-009 | ROI de 2,5x–5,0x y multiplicador >3,1x | No demostrados | Retirar del lenguaje factual; conservar solo como hipótesis explícita o eliminar |
| SCI-010 | 74,05% del territorio en zonas áridas/semiáridas/subhúmedas secas | No equivale a 74,05% en riesgo alto de desertificación | Mantener denominadores y separar aridez de riesgo |
| SCI-011 | I+D 2024: 23.931 M€ y 1,50% del PIB | Figura como dato definitivo INE en el registro previo | Mantener año, perímetro y carácter definitivo |
| SCI-012 | Dependencia energética 69% en 2024 | Debe definirse según Eurostat como dependencia de importaciones netas respecto de energía bruta disponible | No llamarla «energía primaria importada» sin definición |

## 3. Revisión de coherencia aritmética

- 140.000 + 75.000 + 65.000 + 60.000 + 20.000 + 20.000 = **380.000 M€**.
- 380.000 / 20 = **19.000 M€/año** como promedio aritmético.
- 19.000 / 1.690.012 = **1,124%** del PIB nominal 2025 usado como referencia.
- Los cinco primeros ejes suman 360.000 M€; la reserva representa 20.000 M€ y no tiene capitalización identificada.
- La mezcla de fuentes de financiación es una hipótesis de reparto, no compromisos jurídicos o presupuestarios.

## 4. Problemas de trazabilidad detectados

1. Las URLs en el manuscrito no están asociadas de forma consistente a cada cifra y a la definición exacta del indicador.
2. Una cifra puede estar bien copiada y aun así no ser comparable por año, geografía, denominador o perímetro.
3. Algunas metas se presentan cerca de líneas base observadas sin distinguir claramente diagnóstico y objetivo político.
4. Los indicadores de productividad, deuda 2045, agua, ferrocarril y retornos necesitan definiciones formales.
5. Las 18 fichas técnicas no incluyen fuentes enlazadas dentro de cada ficha; la evidencia debe centralizarse en fichas de claim con referencia estable.

## 5. Registro prioritario que debe completarse

| Prioridad | Familia | Campos obligatorios antes de cerrar |
|---|---|---|
| P0 | Energía, agua, H₂, bombeo y almacenamiento | Unidad, frontera del sistema, eficiencia, pérdidas, condiciones, fuente técnica |
| P0 | Inversión, financiación, ROI, deuda y empleo | Año de precios, calendario, CAPEX/OPEX, contrafactual, tasa de descuento |
| P1 | Demografía, productividad, I+D, deuda y dependencia energética | Año estadístico, definición, revisión/provisionalidad |
| P1 | Ferrocarril, puertos y logística | t·km, toneladas, tráfico interior/internacional, modo y año |
| P1 | Agua y desertificación | Balance hídrico, denominadores, usos, cuenca y riesgo |
| P2 | Metas institucionales y de gobernanza | Competencia, indicador de resultado, línea base y autoridad responsable |

## 6. Fuentes primarias consultadas

- INE, Contabilidad Nacional Anual 2023–2025, revisión estadística 2024, 18-09-2026: https://www.ine.es/dyngs/Prensa/CNA2025.htm
- Ministerio de Transportes, Observatorio del Ferrocarril en España 2024, apartado 3.7 «Cuota de mercado del transporte de mercancías»: https://cdn.transportes.gob.es/portal-web-transportes/ferroviario/observatorio/ofe_2024.pdf
- MITECO, reutilización de aguas depuradas: https://www.miteco.gob.es/es/prensa/ultimas-noticias/2024/octubre/aprobado-el-real-decreto-de-reutilizacion-de-las-aguas.html
- Eurostat, dependencia energética, dataset nrg_ind_id: https://ec.europa.eu/eurostat/databrowser/product/view/nrg_ind_id
- MITECO, lucha contra la desertificación: https://www.miteco.gob.es/es/biodiversidad/temas/desertificacion-restauracion/lucha-contra-la-desertificacion/lch_espana.html

## 7. Decisión SCI-01

**No cerrado.** Se han fijado correcciones y límites de presentación, pero falta un inventario semántico completo de todas las afirmaciones materiales en las 30 secciones, anexos y fichas, con identificador estable y evidencia individual. Ninguna afirmación sin fuente adecuada debe permanecer redactada como hecho demostrado.
