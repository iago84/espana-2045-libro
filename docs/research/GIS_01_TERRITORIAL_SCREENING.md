# GIS-01 — Cribado territorial y protocolo de emplazamientos

**Fecha de corte:** 8 de diciembre de 2026  
**Estado:** protocolo y fuentes de cribado; no existen ubicaciones aprobadas.

## 1. Conclusión

No se asignan coordenadas ni parcelas a las 18 instalaciones. Las menciones a arcos territoriales, puertos, suelos degradados o zonas con recurso renovable son hipótesis de búsqueda. Un mapa nacional de capacidad de red, recurso o protección ambiental no acredita por sí solo viabilidad parcelaria.

## 2. Capas mínimas y fuentes

| Capa | Fuente prioritaria | Uso y límite |
|---|---|---|
| Red Natura 2000 y biodiversidad | MITECO Banco de Datos de la Naturaleza | Excluir/analizar afecciones; revisar escala, fecha y especies/hábitats |
| Planificación hidrológica y demarcaciones | MITECO y organismos de cuenca | Disponibilidad, estado, demandas y restricciones; balance mensual y título habilitante |
| Acceso generación y demanda | REE y distribuidoras | Cribado de nudos; solo estudio de acceso/conexión acredita condiciones específicas |
| Riesgo climático | AEMET / PNACC | Sequía, calor, precipitación extrema, incendios e inundación |
| Puertos | Puertos del Estado / autoridades portuarias | Tráfico y capacidad operativa; no confundir toneladas gestionadas con capacidad libre |
| Ferrocarril | ADIF / OTLE | Capacidad, terminales, slots, ancho, electrificación y última milla |
| Suelo y planeamiento | Catastro, SIOSE, CORINE, planeamiento autonómico/municipal | Uso, propiedad y compatibilidad; Catastro no sustituye título ni planeamiento |
| Riesgos físicos | IGN, MITECO, AEMET y protección civil | Pendiente, inundación, costa, incendio, sismicidad y erosión |
| Demanda | Operadores, industria, concesiones y contratos | Off-take y carga real, no demanda teórica |

## 3. Protocolo reproducible

1. Crear un registro de candidatos con ID, geometría, municipio, demarcación, tecnología y versión de datos.
2. Aplicar primero restricciones excluyentes: prohibición legal, incompatibilidad urbanística, ausencia de recurso o imposibilidad técnica evidente.
3. Añadir capas ambientales, hídricas, de red, clima, transporte y usos existentes.
4. Calcular distancias y costes de conexión, transporte, bombeo y acceso; registrar resolución espacial y CRS.
5. Analizar alternativas de tecnología y la opción cero.
6. Consultar a organismos competentes y promotores/operadores para validar datos.
7. Realizar visitas, estudios de campo, geotecnia, hidrogeología y biodiversidad cuando corresponda.
8. Publicar puntuaciones, pesos, exclusiones y sensibilidad; no usar una puntuación agregada para ocultar un impedimento legal.
9. Mantener fecha, URL, licencia, escala, resolución, sistema de referencia y checksum de cada capa.
10. No convertir un candidato de cribado en emplazamiento seleccionado hasta completar due diligence.

## 4. Criterios de exclusión y evaluación

- Disponibilidad hídrica legal y sostenible; no solo proximidad al mar o a un embalse.
- Capacidad de acceso de demanda y/o generación; refuerzos y coste.
- Compatibilidad con Red Natura 2000, hábitats y especies.
- Riesgo de inundación, incendio, calor, sequía, erosión y sismicidad.
- Suelo, titularidad, planeamiento, contaminación y patrimonio.
- Conexión logística real, no distancia geométrica aislada.
- Demanda y contrato/usuario potencial verificable.
- Impactos acumulativos, aceptación social y medidas de compensación.

## 5. Fuentes de partida

- Red Natura 2000: https://www.miteco.gob.es/es/biodiversidad/servicios/banco-datos-naturaleza/informacion-disponible/rednatura_2000_desc.html
- Planes hidrológicos 2022–2027: https://www.miteco.gob.es/es/agua/temas/planificacion-hidrologica/planes-cuenca-2022-2027.html
- Capacidad de acceso de generación REE: https://www.ree.es/es/clientes/generador/acceso-conexion/conoce-la-capacidad-de-acceso
- Capacidad de acceso de demanda REE: https://www.ree.es/es/clientes/consumidor/acceso-conexion/conoce-la-capacidad-de-acceso
- AEMET, servicios climáticos: https://www.aemet.es/es/serviciosclimaticos/cambio_climat
- Puertos del Estado, estadísticas: https://www.puertos.es/datos/estadisticas
- OTLE: https://otle.transportes.gob.es/

## 6. Decisión GIS-01

**No cerrado.** No se inventan ubicaciones. La siguiente entrega GIS válida debe contener candidatos georreferenciados con fuentes oficiales descargadas/versionadas, criterios de exclusión y verificación de campo/administrativa. Hasta entonces, el libro debe hablar de criterios y zonas potenciales, no de emplazamientos viables.
