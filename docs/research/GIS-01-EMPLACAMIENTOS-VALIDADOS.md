# GIS-01 — Emplazamientos candidatos válidos (resultados del análisis GIS)

**Fecha:** 9 de diciembre de 2026  
**Rama:** `gis-01-desarrollo-emplazamientos`  
**Estado:** VACÍO — pendiente de ejecución del overlay secuencial sobre capas oficiales descargadas.  
**Archivo de ejecución:** `scripts/gis-01-overlay-secuencial.py`  
**Capas requeridas:** `docs/research/gis-01-data/layers/` (vacío — pendiente descarga)

---

## 1. Estado de las capas (pendiente descarga)

| Capa | Archivo esperado en `docs/research/gis-01-data/layers/` | Estado | URL de descarga |
|------|----------------------------------------------------------|--------|-----------------|
| Red Natura 2000 | `rn2000-*` (shp/geojson) | Pendiente | MITECO IDE |
| Espacios Naturales Protegidos | `enp-*` (shp/gml) | Pendiente | MITECO IDE |
| Dominio Público Marítimo-Terrestre | `dptm-*` | Pendiente | MITECO Costas |
| Zonas inundables | `zonas_inundables-*` | Pendiente | MITECO Costas |
| Subestaciones REE | `ree_subestaciones-*` | Pendiente | REE ArcGIS REST |
| Circuitos REE | `ree_circuitos-*` | Pendiente | REE ArcGIS REST |
| Demarcaciones hidrográficas | `demarcaciones_hg-*` | Pendiente | MITECO Agua |
| Zonas vulnerables a nitratos | `zonas_nitratos-*` | Pendiente | MITECO Agua |

**CRS de trabajo:** EPSG:25830 (ETRS89 / UTM zona 30N)

---

## 2. Plantilla de registro por emplazamiento candidato

Copiar esta plantilla para cada emplazamiento válido tras el análisis GIS:

```markdown
### ESP-XX-YYY — [Nombre descriptivo]

| Campo | Valor |
|-------|-------|
| ID de emplazamiento | ESP-XX-YYY |
| Instalación | [ID y nombre, ej. 01 Electrolizadora H₂] |
| Municipio | [Municipio] |
| Provincia / CCAA | [Provincia / Comunidad Autónoma] |
| Coordenadas (EPSG:4326) | Lat: ___, Lon: ___ |
| Coordenadas (EPSG:25830) | X: ___, Y: ___ |
| Superficie disponible | [ha] |
| Potencial de recurso | [kWh/m²/día solar, m/s eólico, hm³/año agua, etc.] |
| Restricciones excluyentes detectadas | [Ninguna / Red Natura 2000 / Costas / Espacios protegidos / Zonas inundables] |
| Restricciones condicionantes detectadas | [Red eléctrica <5 km / Demarcación hidrográfica / Zonas vulnerables nitratos / Ordenación territorio] |
| Permisos requeridos | [Evaluación ambiental, agua, costas, industria, seguridad, conexión a red] |
| Organismo competente | [MITECO, Confederación, Autoridad Portuaria, CCAA, Municipio, REE/CNMC] |
| Estado de validación | [Hipótesis / Candidato / Validado / Descartado] |
| Fecha de análisis | [Fecha] |
| Analista | [Nombre] |
| Fuentes cartográficas | [Lista de capas y fechas de acceso] |
```

---

## 3. Matriz de emplazamientos por instalación (pendiente llenar)

| ID | Instalación | Emplazamiento candidato 1 | Emplazamiento candidato 2 | Estado |
|----|-------------|--------------------------|--------------------------|--------|
| 01 | Electrolizadora H₂ | Pendiente | Pendiente | Pendiente |
| 02 | Desalinización SWRO | Pendiente | Pendiente | Pendiente |
| 03 | Biomasa y astillas | Pendiente | Pendiente | Pendiente |
| 04 | Acuicultura y criadero | Pendiente | Pendiente | Pendiente |
| 05 | Astillero offshore | Pendiente | Pendiente | Pendiente |
| 06 | Microred + BESS | Pendiente | Pendiente | Pendiente |
| 08 | Industria verde | Pendiente | Pendiente | Pendiente |
| 10 | Mina reutilizada | Pendiente | Pendiente | Pendiente |
| 12 | Biorrefinería algas | Pendiente | Pendiente | Pendiente |
| 17 | Puerto H₂ | Pendiente | Pendiente | Pendiente |
| 23 | PRO energía azul | Pendiente | Pendiente | Pendiente |
| 24 | FPV/agrivoltaica/WEC | Pendiente | Pendiente | Pendiente |
| 26 | Gasificación CHP | Pendiente | Pendiente | Pendiente |
| 28 | Estabilización red | Pendiente | Pendiente | Pendiente |
| 29 | Almacenamiento tampón H₂ | Pendiente | Pendiente | Pendiente |
| 31 | Baterías larga duración | Pendiente | Pendiente | Pendiente |
| 33 | Bompeo hidráulico | Pendiente | Pendiente | Pendiente |
| 36 | Microgeneración | Pendiente | Pendiente | Pendiente |

---

## 4. Siguientes pasos

1. Descargar las 8 capas listadas en la sección 1 a `docs/research/gis-01-data/layers/`
2. Instalar herramientas GIS: `pip install geopandas shapely pyproj fiona`
3. Crear archivo con las 18 instalaciones candidatas (puntos con coordenadas EPSG:4326)
4. Ejecutar: `py scripts/gis-01-overlay-secuencial.py --instalaciones <archivo> --salida emplazamientos_validados.geojson`
5. Llenar esta plantilla con los resultados válidos
6. Actualizar `CLAIMS_REGISTER.md` con emplazamientos y coordenadas
7. Avanzar a G2 (ingeniería con coordenadas reales) y G3 (modelo financiero con emplazamientos validados)

**No se asignan coordenadas definitivas sin análisis GIS sobre capas oficiales.**
