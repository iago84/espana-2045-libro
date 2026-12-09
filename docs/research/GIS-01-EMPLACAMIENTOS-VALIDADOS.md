# GIS-01 — Emplazamientos candidatos válidos (resultados del análisis GIS)

**Fecha:** 9 de diciembre de 2026  
**Rama:** `gis-01-desarrollo-emplazamientos`  
**Estado:** Análisis parcial ejecutado con 2 de 8 capas disponibles.  
**Archivo de ejecución:** `scripts/gis-01-overlay-directo.py`  
**Capas descargadas:** `docs/research/gis-01-data/layers/`

---

## 1. Estado de las capas (descargadas vs pendientes)

| Capa | Archivo | Estado | Registros | CRS | Fuente |
|------|---------|--------|-----------|-----|--------|
| Red Natura 2000 | `rn2000/Es_Lic_SCI_Zepa_SPA_Medalpatl_202412.geojson` | ✅ Descargado | 1,636 features | EPSG:25830 | MITECO IDE |
| Subestaciones REE | `ree_subestaciones_capacidad.geojson` | ✅ Descargado | 936 features | EPSG:4326 → 25830 | Kynegos (datos REE) |
| Espacios Naturales Protegidos | — | ❌ Pendiente | — | — | MITECO IDE |
| Dominio Público Marítimo-Terrestre | — | ❌ Pendiente | — | — | MITECO Costas |
| Zonas inundables | — | ❌ Pendiente | — | — | MITECO Costas |
| Circuitos REE | — | ❌ Pendiente | — | — | REE ArcGIS REST |
| Demarcaciones hidrográficas | — | ❌ Pendiente | — | — | MITECO Agua |
| Zonas vulnerables a nitratos | — | ❌ Pendiente | — | — | MITECO Agua |

**CRS de trabajo:** EPSG:25830 (ETRS89 / UTM zona 30N)

---

## 2. Resultado del overlay secuencial (capas disponibles)

**Fecha de ejecución:** 9 de diciembre de 2026  
**Capas aplicadas:** Red Natura 2000 (excluyente), Subestaciones REE (proximidad <5 km)  
**Capas pendientes:** ENP, costas, zonas inundables, circuitos REE, demarcaciones hidrográficas, zonas vulnerables nitratos

### Resumen

| Métrica | Valor |
|---------|-------|
| Total instalaciones evaluadas | 18 |
| Válidas (sin restricciones excluyentes) | 16 |
| Descartadas (Red Natura 2000) | 2 |
| Cerca de subestación REE (<5 km) | 6 |

### Detalle por instalación

| ID | Instalación | Coordenadas (EPSG:4326) | Estado | Restricciones detectadas |
|----|-------------|------------------------|--------|-------------------------|
| 01 | Electrolizadora H₂ Verde | (-5.41, 36.14) | ✅ Candidato | Cerca subestación REE (<5 km) |
| 02 | Desalinización SWRO | (-2.72, 36.72) | ✅ Candidato | — |
| 03 | Biomasa y Astillas | (-4.72, 41.65) | ✅ Candidato | Cerca subestación REE (<5 km) |
| 04 | Acuicultura y Criadero | (-8.54, 42.88) | ✅ Candidato | Cerca subestación REE (<5 km) |
| 05 | Astillero Plataformas Offshore | (-6.23, 36.50) | ❌ Descartado | Red Natura 2000 (excluyente) |
| 06 | Microred Control + Baterías | (-3.70, 40.42) | ✅ Candidato | Cerca subestación REE (<5 km) |
| 08 | Industria Verde | (-5.41, 36.13) | ✅ Candidato | — |
| 10 | Mina Reutilizada | (-5.85, 43.36) | ✅ Candidato | — |
| 12 | Biorrefinería Algas + CO₂ | (-6.23, 36.50) | ❌ Descartado | Red Natura 2000 (excluyente) |
| 17 | Estación Repostaje H₂ | (-5.41, 36.12) | ✅ Candidato | — |
| 23 | Energía Azul PRO | (-8.77, 42.58) | ✅ Candidato | — |
| 24 | FPV/Agrivoltaica/WEC | (-2.72, 36.72) | ✅ Candidato | — |
| 26 | Gasificador CHP | (-3.70, 40.42) | ✅ Candidato | Cerca subestación REE (<5 km) |
| 28 | Estabilización Red | (-3.70, 40.42) | ✅ Candidato | Cerca subestación REE (<5 km) |
| 29 | Almacenamiento Tampón H₂ | (-5.41, 36.12) | ✅ Candidato | — |
| 31 | Baterías Larga Duración | (-3.00, 39.00) | ✅ Candidato | — |
| 33 | Bompeo Hidráulico | (-4.50, 39.80) | ✅ Candidato | — |
| 36 | Microgeneración | (-3.00, 40.00) | ✅ Candidato | — |

### Instalaciones descartadas

| ID | Instalación | Motivo | Coordenadas |
|----|-------------|--------|-------------|
| 05 | Astillero Plataformas Offshore | Interseca Red Natura 2000 | (-6.23, 36.50) |
| 12 | Biorrefinería Algas + CO₂ | Interseca Red Natura 2000 | (-6.23, 36.50) |

---

## 3. Plantilla de registro por emplazamiento candidato

Las instalaciones válidas (16) requieren verificación adicional con las capas pendientes (ENP, costas, zonas inundables, demarcaciones hidrográficas, zonas vulnerables nitratos) antes de ser confirmadas como emplazamientos definitivos.

**Plantilla por emplazamiento:**

```markdown
### ESP-XX-YYY — [Nombre descriptivo]

| Campo | Valor |
|-------|-------|
| ID de emplazamiento | ESP-XX-YYY |
| Instalación | [ID y nombre] |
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

## 4. Matriz de emplazamientos por instalación (estado actual)

| ID | Instalación | Estado overlay (capas actuales) | Pendiente de verificación |
|----|-------------|--------------------------------|--------------------------|
| 01 | Electrolizadora H₂ | ✅ Candidato (cerca REE) | ENP, costas, inundables, aguas, nitratos |
| 02 | Desalinización SWRO | ✅ Candidato | ENP, costas, inundables, aguas, nitratos |
| 03 | Biomasa y astillas | ✅ Candidato (cerca REE) | ENP, costas, inundables, aguas, nitratos |
| 04 | Acuicultura | ✅ Candidato (cerca REE) | ENP, costas, inundables, aguas, nitratos |
| 05 | Astillero offshore | ❌ Descartado (RN2000) | — |
| 06 | Microred + BESS | ✅ Candidato (cerca REE) | ENP, costas, inundables, aguas, nitratos |
| 08 | Industria verde | ✅ Candidato | ENP, costas, inundables, aguas, nitratos |
| 10 | Mina reutilizada | ✅ Candidato | ENP, costas, inundables, aguas, nitratos |
| 12 | Biorrefinería algas | ❌ Descartado (RN2000) | — |
| 17 | Puerto H₂ | ✅ Candidato | ENP, costas, inundables, aguas, nitratos |
| 23 | PRO energía azul | ✅ Candidato | ENP, costas, inundables, aguas, nitratos |
| 24 | FPV/agrivoltaica/WEC | ✅ Candidato | ENP, costas, inundables, aguas, nitratos |
| 26 | Gasificación CHP | ✅ Candidato (cerca REE) | ENP, costas, inundables, aguas, nitratos |
| 28 | Estabilización red | ✅ Candidato (cerca REE) | ENP, costas, inundables, aguas, nitratos |
| 29 | Almacenamiento tampón H₂ | ✅ Candidato | ENP, costas, inundables, aguas, nitratos |
| 31 | Baterías larga duración | ✅ Candidato | ENP, costas, inundables, aguas, nitratos |
| 33 | Bompeo hidráulico | ✅ Candidato | ENP, costas, inundables, aguas, nitratos |
| 36 | Microgeneración | ✅ Candidato | ENP, costas, inundables, aguas, nitratos |

---

## 5. Dependencias para G2 y G3

| Puerta | Dato requerido de GIS-01 | Estado |
|--------|-------------------------|--------|
| G2 (Ingeniería) | Coordenadas válidas, potencial de recurso, distancia a subestación REE | Parcial (6 instalaciones cerca de REE) |
| G3 (Economía) | Emplazamiento validado, distancia a red, permisos requeridos | Parcial (solo 16 de 18 válidas con capas actuales) |

**Sin las capas restantes (ENP, costas, zonas inundables, demarcaciones hidrográficas, zonas vulnerables nitratos), el análisis GIS-01 está incompleto y las coordenadas actuales son hipotéticas.**

---

## 6. Siguientes pasos

1. Descargar las 6 capas restantes a `docs/research/gis-01-data/layers/`:
   - ENP: https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/biodiversidad/enp.html
   - Costas/DPTM: https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/costas-medio-marino.html
   - Zonas inundables: https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/costas-medio-marino.html
   - Demarcaciones hidrográficas: https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/agua.html
   - Zonas vulnerables nitratos: https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/agua.html
   - Circuitos REE: https://georedservices.ree.es/arcgis_ags1/rest/services/WEBREE/Instalaciones_RdT_WEBREE/MapServer/11

2. Re-ejecutar el overlay: `py scripts/gis-01-overlay-directo.py`

3. Llenar la plantilla de registro con los resultados finales

4. Actualizar `CLAIMS_REGISTER.md` con emplazamientos y coordenadas validadas

5. Avanzar a G2 (ingeniería con coordenadas reales) y G3 (modelo financiero con emplazamientos validados)

**Las coordenadas actuales son hipotéticas (puntos aproximados en regiones mencionadas). No son emplazamientos validados hasta completar el análisis con todas las capas.**
