# ED-01 — Auditoría editorial, bibliográfica y de coherencia

**Fecha de corte:** 8 de diciembre de 2026  
**Estado:** revisión documental inicial; pendiente edición de estilo y revisión externa.

## 1. Inventario editorial observado

- Estructura canónica: 6 partes y 30 secciones según `docs/book/sections_manifest.json`.
- El manuscrito compilado inspeccionado contiene aproximadamente 19.169 palabras, 767 apariciones numéricas detectables y 54 URLs. El recuento debe regenerarse desde el builder para evitar diferencias por normalización.
- El catálogo incluye 18 fichas conceptuales, de 194–222 palabras por ficha, sin URL de fuente dentro de cada ficha.
- Existen anexos de fuentes, glosario, metodología de balances, actores, marco legal y preguntas frecuentes.
- El estado editorial en el manifiesto permanece como borrador; no existe autorización de publicación.

## 2. Hallazgos de coherencia

1. **Años de referencia:** población, deuda, I+D, dependencia energética y PIB usan años distintos. Debe incorporarse una tabla «año de referencia por indicador» y no presentar esos datos como fotografía simultánea.
2. **Línea base ferroviaria:** actualizar la cuota con el OFE 2024: España 3,4% en 2023 y 3,2% en 2024; UE 16,9% en 2023. No usar 2,8% como dato 2023.
3. **Agua:** distinguir agua desalada producida, agua regenerada producida, agua reutilizada efectiva, capacidad instalada, pérdidas y demanda. La cifra de ~400 hm³/año comunicada por MITECO corresponde a reutilización actual, no valida la meta >3.500 hm³/año.
4. **Bombeo:** mantener la energía potencial de 27,25 MWh para 50.000 m³ a 200 m; con 78% de turbina-generador, aproximadamente 21,3 MWh brutos. No llamar 78% rendimiento round-trip.
5. **Hidrógeno:** distinguir agua estequiométrica, alimentación purificada y consumo total; distinguir potencia de electrólisis, producción de H₂, inventario energético y potencia de descarga.
6. **ROI/multiplicador:** no presentarlos como resultados sin flujos, tasa de descuento, contrafactual y método.
7. **Instituciones:** fundación, fondo, autoridad administrativa y tribunal son figuras distintas; no usar términos como «arbitraje vinculante» sin base jurídica.
8. **PDF:** la edición heredada no está reconciliada con el manuscrito y no es apta para imprenta.

## 3. Bibliografía y notas

Cada referencia debe incorporar autor institucional, título exacto, fecha de publicación/actualización, fecha de consulta, URL persistente, tabla/página o artículo, indicador que respalda, unidad, geografía y limitaciones. Para datos estadísticos se debe conservar la serie/dataset, no solo una nota de prensa. Para afirmaciones técnicas se requiere literatura revisada por pares, norma, documentación técnica o evidencia de demostrador adecuada.

No se considera cita suficiente una URL genérica a una institución. Tampoco una fuente secundaria sustituye a la fuente primaria cuando esta existe.

## 4. Decisiones de edición

- Mantener la voz de libro blanco, diferenciando diagnóstico, propuesta, hipótesis y recomendación.
- Marcar todas las metas como «objetivo propuesto» hasta que exista modelo de viabilidad.
- Añadir fecha de corte y nota de provisionalidad a datos cambiantes.
- Eliminar adjetivos de certeza («garantiza», «asegura», «viable», «rentable») salvo evidencia.
- Definir siglas en primera aparición y mantener un glosario consistente.
- Revisar tablas para que cada columna indique unidad y año.
- Separar anexos técnicos extensos del hilo narrativo si dificultan lectura.
- No ampliar texto para aumentar páginas; desarrollar solo donde falten método, evidencia o consecuencias.

## 5. Decisión ED-01

**No cerrado.** Se han fijado correcciones y reglas editoriales. Falta cotejo frase a frase de las 30 secciones, bibliografía completa y revisión independiente. El manuscrito debe seguir etiquetado como borrador consolidado.
