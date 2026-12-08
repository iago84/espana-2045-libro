# Revisión territorial inicial — ESPAÑA 2045

**Fecha de corte:** 8 de diciembre de 2026.  
**Estado:** marco de evaluación y fuentes de datos identificadas. No se han aprobado emplazamientos ni se ha realizado un análisis GIS completo.

## 1. Conclusión inicial

El catálogo contiene 18 instalaciones y el texto propone ubicaciones estratégicas de forma general, pero todavía no aporta para cada instalación coordenadas, municipio, parcela, capacidad, demanda asociada, disponibilidad hídrica, punto de conexión, situación ambiental, permisos ni coste de transporte.

Por tanto, el libro aún no puede afirmar que un emplazamiento concreto sea viable. Las expresiones «arco mediterráneo», «polos portuarios» o «suelos degradados» deben entenderse como hipótesis de búsqueda, no como decisiones de localización.

## 2. Fuentes geoespaciales y sectoriales prioritarias

| Capa / fuente | Uso en la evaluación | Observación |
|---|---|---|
| MITECO — Red Natura 2000 | Detectar ZEC, ZEPA y restricciones de conservación | La cartografía nacional está disponible en SHP, GeoJSON, GML y KMZ; revisar escala y fecha de cada capa |
| MITECO — Planes hidrológicos 2022–2027 | Recursos, demandas, masas de agua, estado, objetivos, restricciones y demarcación | Los planes vigentes abarcan 25 demarcaciones; se debe usar el plan y organismo competente de cada zona |
| MITECO — Demarcaciones hidrográficas | Asignar cada emplazamiento a su demarcación y autoridad competente | No confundir límites autonómicos con límites de cuenca |
| Red Eléctrica — capacidad de acceso de generación | Cribar nudos de transporte y capacidad disponible/ocupada | La publicación actualizada el 3-11-2026 es informativa; prevalece el estudio específico de cada solicitud |
| Red Eléctrica — capacidad de acceso de demanda | Evaluar electrolizadores, bombeo y grandes consumidores | Separar acceso de generación y acceso de demanda; no suponer que un nudo con capacidad de generación admite consumo industrial |
| AEMET — Escenarios PNACC | Riesgo climático, temperatura, precipitación, sequía y extremos | Emplear escenarios regionalizados AR6 y documentar incertidumbre |
| Puertos del Estado | Tráfico, capacidad logística, mercancías, contenedores y especialización portuaria | En 2025 los puertos de interés general movieron alrededor de 556,2 Mt; no equivale a capacidad libre |
| ADIF / OTLE | Corredores, terminales, capacidad ferroviaria y cuota modal | La distancia a una vía no equivale a conexión intermodal operativa |
| SIOSE / CORINE / Catastro / planeamiento | Cobertura y uso del suelo, propiedad, clasificación y restricciones | Requiere contraste con cartografía autonómica y municipal actualizada |
| MITECO / AEMET / IGN | Inundabilidad, incendios, erosión, pendientes, costas y riesgos naturales | Las capas nacionales sirven para cribado, no sustituyen estudios de parcela |

Fuentes:
- Red Natura 2000: https://www.miteco.gob.es/es/biodiversidad/servicios/banco-datos-naturaleza/informacion-disponible/rednatura_2000_desc.html
- Planes hidrológicos vigentes: https://www.miteco.gob.es/es/agua/temas/planificacion-hidrologica/planes-cuenca-2022-2027.html
- Cartografía de demarcaciones: https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/agua/demarcaciones-hidrograficas-phc-2022-2027.html
- Capacidad de acceso de generación: https://www.ree.es/es/clientes/generador/acceso-conexion/conoce-la-capacidad-de-acceso
- Capacidad de acceso de demanda: https://www.ree.es/es/clientes/consumidor/acceso-conexion/conoce-la-capacidad-de-acceso
- Proyecciones climáticas AEMET: https://www.aemet.es/es/serviciosclimaticos/cambio_climat
- Estadísticas Puertos del Estado: https://www.puertos.es/datos/estadisticas
- OTLE: https://otle.transportes.gob.es/

## 3. Requisitos de evaluación por tipo de instalación

### Agua y desalación
- Disponibilidad de agua de mar/salobre y calidad de toma.
- Sensibilidad de hábitats, praderas marinas y zonas de cría.
- Emisario, dilución y acumulación de salmuera; temperatura y productos de pretratamiento.
- Acceso eléctrico, consumo horario, respaldo y coste de conexión.
- Cota de entrega, desnivel y energía de bombeo hasta los usuarios.
- Demanda real, concesiones, calidad requerida y red de distribución.
- Compatibilidad con planificación hidrológica y evaluación ambiental.

### Bombeo hidroeléctrico y almacenamiento
- Par de embalses o depósitos, desnivel útil, volumen y ciclo de operación.
- Geología, estabilidad, filtraciones, sismicidad y riesgo de rotura.
- Disponibilidad de agua, evaporación y restricciones de cuenca.
- Capacidad de conexión de generación y demanda.
- Afección a cauces, hábitats, paisaje, patrimonio y usos existentes.
- Rendimiento de ciclo completo, potencia, energía útil, duración y servicios de red.

### Hidrógeno y derivados
- Proximidad a electricidad renovable y capacidad de demanda de red.
- Fuente y autorización de agua, tratamiento y consumo total.
- Distancia a demanda industrial, terminal portuaria y almacenamiento.
- Seguridad industrial, distancias, emergencias, compresión y transporte.
- Compatibilidad de materiales y normativa de conexión; no presumir blending.
- Mercado/off-take documentado y alternativa de uso eléctrico directo.

### Agroalimentación, pesca y acuicultura
- Suelo, agua, productividad, salinidad, erosión y adaptación climática.
- Régimen de propiedad y estructura parcelaria.
- Acceso a energía, frío, procesado, agua y logística.
- Estado de masas de agua, calidad ecológica, cuotas y límites de captura.
- Capacidad de carga, bioseguridad y residuos de acuicultura.
- Impacto sobre hábitats, paisaje, comunidades y empleo local.

### Puertos, ferrocarril e industria
- Capacidad real de terminales, accesos, patios y última milla.
- Compatibilidad de mercancías, ancho de vía, electrificación y slots.
- Disponibilidad de suelo industrial, potencia, agua y tratamiento.
- Acceso a materias primas, proveedores, mano de obra y demanda.
- Riesgo de congestión, contaminación, ruido y emisiones acumulativas.

## 4. Matriz de evaluación de emplazamientos

Cada alternativa deberá puntuar y documentar, al menos:

| Criterio | Evidencia mínima |
|---|---|
| Recurso físico | Datos medidos o series oficiales; incertidumbre |
| Demanda / off-take | Consumo, contrato, usuario o demanda potencial |
| Agua | Balance anual y mensual, título habilitante, calidad y coste |
| Energía y red | Nudo, capacidad de generación/demanda, conexión y refuerzos |
| Territorio | Suelo, propiedad, planeamiento y compatibilidad urbanística |
| Biodiversidad | Red Natura 2000, hábitats, especies, conectividad y evaluación |
| Riesgos climáticos | Sequía, inundación, calor, incendio, erosión y escenarios |
| Logística | Accesos, distancia, capacidad y coste por modo |
| Permisos | Órganos competentes, plazos, informes y autorizaciones |
| Economía | CAPEX/OPEX, conexión, agua, suelo, operación y externalidades |
| Aceptación social | Población afectada, participación, beneficios y compensaciones |
| Alternativas | Opción cero, otras ubicaciones y tecnología alternativa |

No se recomienda una puntuación ponderada opaca. Primero deben aplicarse criterios excluyentes (prohibiciones, incompatibilidad legal, ausencia de recurso o de conexión); después, comparar las alternativas viables con ponderaciones públicas y análisis de sensibilidad.

## 5. Alertas de localización detectadas

1. **Arco mediterráneo:** no es una unidad de disponibilidad hídrica ni eléctrica. La localización requiere analizar demarcación, acuíferos, sequía, Red Natura 2000, salmuera, conexión y demanda por emplazamiento.
2. **Desalación interior:** el agua producida en costa no está disponible en el interior sin transporte, bombeo, almacenamiento y coste energético. El balance debe incluir toda la cadena.
3. **Electrolizadores en puertos:** la proximidad portuaria no garantiza demanda, capacidad de red, agua, almacenamiento, seguridad ni mercado de derivados.
4. **Bombeo en embalses existentes:** no basta con que existan dos masas de agua; se necesitan desnivel, volumen útil, permisos, compatibilidad de explotación y evaluación ambiental.
5. **Suelos degradados:** la categoría «degradado» no elimina titularidad, planeamiento, contaminación, biodiversidad, inundabilidad o patrimonio.
6. **Capacidad de red:** la capacidad publicada por REE es informativa y está sujeta al estudio específico de cada solicitud. No se debe prometer acceso a partir de un mapa preliminar.

## 6. Próxima fase territorial

1. Convertir las 18 fichas del catálogo en registros geográficos con ID estable y requisitos técnicos.
2. Definir para cada tecnología la unidad de análisis (parcela, nodo, corredor, cuenca o puerto).
3. Descargar las capas oficiales y conservar fecha, licencia, escala, CRS y versión.
4. Crear un SIG nacional de cribado con capas de exclusión y capas de oportunidad.
5. Seleccionar varias alternativas por tecnología, sin fijar una ubicación única prematuramente.
6. Ejecutar balances de agua, energía y logística por alternativa.
7. Validar las alternativas con los organismos de cuenca, gestores de red, autoridades ambientales y titulares de infraestructura.
8. Incorporar mapas y fichas de emplazamiento al anexo técnico; el cuerpo del libro mostrará solo resultados consolidados.

**Criterio de aceptación:** ninguna localización se publicará como viable sin coordenadas, fuente de datos, restricciones, conexión, balance de recursos, permisos identificados y comparación de alternativas.
