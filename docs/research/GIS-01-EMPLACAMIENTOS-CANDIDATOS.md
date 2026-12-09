# GIS-01 — Emplazamientos candidatos para las 18 instalaciones (criterios de búsqueda)

**Fecha:** 9 de diciembre de 2026  
**Rama:** `gis-01-desarrollo-emplazamientos`  
**Estado:** marco de trabajo; coordenadas y emplazamientos definitivos pendiente de análisis GIS sobre capas oficiales.  
**Prompt aplicado:** `08_TERRITORIAL_AND_GIS_ANALYST.md`, `07_LEGAL_POLICY_AND_GOVERNANCE_REVIEWER.md`

---

## 1. Inventario de capas cartográficas oficiales disponibles

Todas las capas son de acceso público y gratuito. Ninguna se ha descargado aún en este entorno; las URLs se listan para descarga posterior.

| Capa | Tipo | Fuente | URL de descarga | Formato | Escala | Última actualización | Estado |
|------|------|--------|-----------------|---------|--------|----------------------|--------|
| Red Eléctrica: Subestaciones | Restricción condicionante / recurso | REE (ArcGIS REST) | `https://georedservices.ree.es/arcgis_ags1/rest/services/WEBREE/Instalaciones_RdT_WEBREE/MapServer/3` | GeoJSON/JSON/PBF | Nacional | — | Pendiente descarga |
| Red Eléctrica: Circuitos | Restricción condicionante | REE (ArcGIS REST) | `https://georedservices.ree.es/arcgis_ags1/rest/services/WEBREE/Instalaciones_RdT_WEBREE/MapServer/11` | GeoJSON/JSON/PBF | Nacional | — | Pendiente descarga |
| Red Eléctrica: Capacidad acceso por SET | Recurso | Kynegos (datos REE) | `https://ky-datamart.kynegos.com/dataset/subestaciones-de-transporte` | CSV/GeoJSON/SHP | Nacional | 07/10/2025 | Pendiente descarga |
| Red Eléctrica: España Boundaries | Marco territorial | REE (ArcGIS REST) | `https://georedservices.ree.es/arcgis_ags1/rest/services/SpainBoundaries` | FeatureServer | Nacional | — | Pendiente descarga |
| Red Natura 2000 (ZEC/ZEPA) | Restricción excluyente | MITECO (IDE) | `https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/servicios/banco-datos-naturaleza/3-rn2000/rn2000-shp.zip` | SHP | 1:50.000 | 31/12/2025 | Pendiente descarga |
| Red Natura 2000 (GeoJSON) | Restricción excluyente | MITECO (IDE) | `https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/servicios/banco-datos-naturaleza/3-rn2000/rn2000-geojson.zip` | GeoJSON | 1:50.000 | 31/12/2025 | Pendiente descarga |
| Espacios Naturales Protegidos (ENP) | Restricción excluyente | MITECO (IDE) | `https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/biodiversidad/enp.html` | SHP/GML | 1:50.000 | 31/12/2025 | Pendiente descarga |
| Dominio Público Marítimo-Terrestre | Restricción excluyente/condicionante | MITECO (Costas) | `https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/costas-medio-marino.html` | Vector/Raster | — | — | Pendiente descarga |
| Zonas Inundables (origen marino) | Restricción excluyente | MITECO (Costas) | `https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/costas-medio-marino.html` | Vector | — | — | Pendiente descarga |
| Demarcaciones hidrográficas | Recurso / restricción condicionante | MITECO (Agua) | `https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/agua.html` | Vector | — | — | Pendiente descarga |
| Masas de agua PHC 2022-2027 | Recurso / restricción condicionante | MITECO (Agua) | `https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/agua.html` | Vector | — | — | Pendiente descarga |
| Zonas vulnerables a nitratos | Restricción condicionante | MITECO (Agua) | `https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/agua.html` | Vector | — | — | Pendiente descarga |
| EEA Natura 2000 (vector) | Restricción excluyente (UE) | EEA | `https://www.eea.europa.eu/en/datahub/datahubitem-view/6fc8ad2d-195d-40f4-bdec-576e7d1268e4` | SHP/Geopackage | UE27 | versión end 2024 | Pendiente descarga |

**CRS de trabajo:** EPSG:25830 (ETRS89 / UTM zona 30N) para análisis peninsular; EPSG:4326 para intercambio de coordenadas brutas.

---

## 2. Protocolo de superposición (overlay) por tipo de instalación

Cada emplazamiento candidato debe pasar el siguiente filtro secuencial:

| Paso | Capa | Tipo de restricción | Acción si hay superposición |
|------|------|---------------------|----------------------------|
| 1 | Red Natura 2000 (ZEC/ZEPA) | Excluyente | Descartar emplazamiento |
| 2 | Espacios Naturales Protegidos (ENP) | Excluyente | Descartar emplazamiento |
| 3 | Dominio Público Marítimo-Terrestre | Excluyente (para costa) | Descartar o requerir concesión especial |
| 4 | Zonas inundables (origen marino/fluvial) | Excluyente/condicionante | Descartar o requerir protección especial |
| 5 | Red Eléctrica (subestaciones, circuitos) | Condicionante / recurso | Priorizar proximity < 5 km a subestación de transporte |
| 6 | Demarcaciones hidrográficas / masas de agua | Condicionante | Verificar disponibilidad de agua y vertidos |
| 7 | Zonas vulnerables a nitratos | Condicionante | Restringir actividades ganaderas/agrícolas intensivas |
| 8 | Ordenación del territorio y urbanismo (CCAA) | Condicionante | Verificar suelo compatible (industrial/infraestructura) |

**Regla:** Una restricción excluyente descarta el emplazamiento sin excepción. Las restricciones condicionantes requieren estudio de impacto y permiso específico.

---

## 3. Matriz de emplazamientos candidatos por instalación (criterios de búsqueda)

Las coordenadas y emplazamientos definitivos están **pendiente de análisis GIS** sobre las capas listadas. Esta matriz define qué buscar y dónde, no resultados válidos.

| ID | Instalación | Tipo de emplazamiento buscado | Regiones candidatos (ejemplos, pendiente verificación) | Capas clave a consultar | Criterios de exclusión prioritarios | Estado |
|----|-------------|------------------------------|------------------------------------------------------|------------------------|-----------------------------------|--------|
| 01 | Electrolizadora H₂ Verde | Zona industrial cerca de subestación de transporte + punto de entrega H₂ | Andalucía (Algeciras/Cádiz), Huelva, Murcia, Comunidad Valenciana (Sagunto) | Subestaciones REE, Red Natura 2000, Costas, Ordenación territorio | Red Natura, costas, sin conexión red | Pendiente |
| 02 | Desalinización SWRO + Potabilización | Costa con dominio público marítimo-terrestre, cerca de demanda urbana/agrícola | Costa del Sol, Campo de Dalías (Almería), Campo de Cartagena, Costa Brava | Dominio público marítimo-terrestre, Red Natura 2000, Zonas inundables marino, Demarcaciones hidrográficas | Red Natura, costas protegidas, zonas inundables | Pendiente |
| 03 | Biomasa y Astillas (Agroforestería) | Zona rural con superficie forestal/agrícola disponible | Castilla y León, Castilla-La Mancha, Extremadura, Galicia | Espacios Naturales Protegidos, Superficie forestal (SIGPAC), Red Natura 2000 | Espacios protegidos, suelo no rústico compatible | Pendiente |
| 04 | Acuicultura y Criadero | Costa o zona interior con agua de calidad, cerca de demanda | Galicia, Andalucía (Costa del Sol), Región de Murcia, Comunidad Valenciana | Dominio público marítimo-terrestre, Masas de agua, Red Natura 2000 | Red Natura, costas protegidas, zonas vulnerables nitratos | Pendiente |
| 05 | Astillero Plataformas Flotantes Offshore | Puerto con dique, frente marítimo, cerca de zona eólica offshore | Bahía de Cádiz, Huelva, Cartagena, Valencia, Barcelona | Dominio público marítimo-terrestre, Puertos, Red Natura 2000, Costas | Red Natura, costas, zonas militares | Pendiente |
| 06 | Microred Control + Baterías | Zona industrial o logística cerca de subestación de transporte | Madrid, Barcelona, Valencia, Sevilla, Zaragoza | Subestaciones REE, Red Natura 2000, Ordenación territorio | Red Natura, suelo no industrial | Pendiente |
| 08 | Nueva Industria (Acero Verde, Amoníaco, Bioplásticos, Sales/Cal) | Polígono industrial grande, cerca de puerto y red eléctrica | Bahía de Algeciras, Huelva, Cartagena, Tarragona, Bilbao | Subestaciones REE, Puertos, Red Natura 2000, Ordenación territorio | Red Natura, costas, suelo no industrial | Pendiente |
| 10 | Pozo Vertical / Mina Reutilizada | Zona minera con cavidad existente, cerca de red eléctrica | Asturias, León, Palencia, Teruel, Aragón | Espacios Naturales Protegidos, Minería (IGME), Red Eléctrica, Red Natura 2000 | Espacios protegidos, inestabilidad geológica | Pendiente |
| 12 | Biorrefinería Algas + Captura CO₂ | Costa o zona interior cerca de fuente CO₂ (industria/central) | Bahía de Cádiz, Huelva, Cartagena, Tarragona, Valencia | Dominio público marítimo-terrestre, Red Natura 2000, Emisiones industriales | Red Natura, costas, zonas protegidas | Pendiente |
| 17 | Estación Repostaje H₂ y Puerto H₂ | Puerto con frente marítimo, cerca de corredores H₂ | Algeciras, Huelva, Cartagena, Valencia, Barcelona, Bilbao | Dominio público marítimo-terrestre, Puertos, Red Natura 2000, Red Eléctrica | Red Natura, costas, zonas militares | Pendiente |
| 23 | Energía Azul PRO en Ría + Extracción Minerales | Ría con gradiente salino, cerca de puerto | Ría de Arousa (Galicia), Ría de Vigo, Bahía de Cádiz | Dominio público marítimo-terrestre, Red Natura 2000, Masas de agua, Costas | Red Natura, costas protegidas, zonas inundables | Pendiente |
| 24 | FPV (Solar Flotante), Agrivoltaica, WEC + Desalinización | Embalse o costa con recurso solar/oleaje | Embalses de Castilla-La Mancha/Extremadura, Costa de Almería/Murcia | Red Natura 2000, Dominio público marítimo-terrestre, Zonas inundables, Hidrografía | Red Natura, costas, zonas protegidas | Pendiente |
| 26 | Gasificador + CHP + Captura CO₂ + Red de Calor | Zona industrial con biomasa/residuos cerca de red de calor | Polígonos industriales de Madrid, Barcelona, Sevilla, Valencia | Red Eléctrica, Red Natura 2000, Ordenación territorio, Zonas vulnerables nitratos | Red Natura, suelo no industrial | Pendiente |
| 28 | Potenciación Eléctrica y Estabilización de Red | Cerca de subestación de transporte de REE | Nudos principales de REE (Madrid, Barcelona, Sevilla, Valencia, Zaragoza) | Subestaciones REE, Circuitos REE, Red Natura 2000 | Red Natura, suelo no industrial | Pendiente |
| 29 | Almacenamiento Tampón H₂ (Colchón Corto Plazo) | Cerca de punto de entrega H₂ o puerto H₂ | Cerca de estaciones de repostaje H₂ previstas, puertos | Puertos, Red Eléctrica, Red Natura 2000, Ordenación territorio | Red Natura, costas | Pendiente |
| 31 | Baterías Nueva Generación (Hierro-Aire, Flujo, Gravedad, Aire Comprimido) | Zona con espacio para infraestructura grande, cerca de renovables | Zonas con parques eólicos/solares (Castilla-La Mancha, Aragón, Extremadura) | Red Eléctrica, Red Natura 2000, Recurso eólico/solar (AEMET/REE) | Red Natura, suelo no industrial | Pendiente |
| 33 | Bompeo Inteligente e Hidráulica de Precisión | Embalse o depósito con salto, cerca de red eléctrica | Embalses de Tajo, Duero, Guadiana, Ebro | Demarcaciones hidrográficas, Embalses (SAIH), Red Eléctrica, Red Natura 2000 | Red Natura, zonas inundables, cauces protegidos | Pendiente |
| 36 | Microgeneración Descentralizada | Municipio < 20.000 habitantes, cerca de demanda local | Zonas rurales de cualquier CCAA | Red Natura 2000, Ordenación territorio municipal, Red Eléctrica de distribución | Red Natura, suelo no compatible | Pendiente |

---

## 4. Plantilla de registro por emplazamiento candidato

Para cada emplazamiento validado tras análisis GIS, se debe registrar:

| Campo | Valor |
|-------|-------|
| ID de emplazamiento | `ESP-XX-YYY` (XX = ID instalación, YYY = correlativo) |
| Instalación | ID y nombre |
| Nombre descriptivo | Ej. "Polígono Industrial Los Barrios — parcela X" |
| Municipio | |
| Provincia / CCAA | |
| Coordenadas (EPSG:4326) | Lat: ___, Lon: ___ |
| Coordenadas (EPSG:25830) | X: ___, Y: ___ |
| Superficie disponible | ha |
| Potencial de recurso | kWh/m²/día (solar), m/s (eólico), hm³/año (agua), etc. |
| Restricciones excluyentes detectadas | Ninguna / Red Natura 2000 / Costas / Espacios protegidos / Zonas inundables |
| Restricciones condicionantes detectadas | Red eléctrica < 5 km / Demarcación hidrográfica / Zonas vulnerables nitratos / Ordenación territorio |
| Permisos requeridos | Evaluación ambiental, agua, costas, industria, seguridad, conexión a red |
| Organismo competente | MITECO, Confederación, Autoridad Portuaria, CCAA, Municipio, REE/CNMC |
| Estado de validación | Hipótesis / Candidato / Validado / Descartado |
| Fecha de análisis | |
| Analista | |
| Fuentes cartográficas | Lista de capas y fechas de acceso |

---

## 5. Dependencias para G2 y G3

| Puerta | Dato requerido de GIS-01 | Por qué lo necesita |
|--------|-------------------------|---------------------|
| G2 (Ingeniería) | Coordenadas, potencial de recurso (solar, eólico, hídrico), distancia a subestación REE | Perfiles horarios de recurso y demanda, límites de conexión a red |
| G3 (Economía) | Emplazamiento validado, distancia a red, permisos requeridos | CAPEX de conexión, OPEX de transporte, costes de permisos |

**Sin GIS-01 completado, G2 y G3 no pueden cerrar con datos reales.**

---

## 6. Siguiente acción concreta

1. Descargar las capas listadas en la sección 1 (REE ArcGIS REST, MITECO IDE SHP/GeoJSON, EEA Natura 2000).
2. Reproyectar todo a EPSG:25830.
3. Ejecutar el overlay secuencial (pasos 1-8) para cada una de las 18 instalaciones.
4. Registrar los emplazamientos candidatos válidos en esta plantilla.
5. Actualizar `CLAIMS_REGISTER.md` con los emplazamientos validados y sus coordenadas.

**No se asignan coordenadas definitivas sin análisis GIS sobre las capas oficiales.** Las regiones listadas en la sección 3 son ejemplos de dónde buscar, no emplazamientos validados.
