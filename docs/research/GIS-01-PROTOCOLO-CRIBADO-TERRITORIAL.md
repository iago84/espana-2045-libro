# GIS-01 — Protocolo de cribado territorial y emplazamientos — puerta GIS-01

**Fecha:** 8 de diciembre de 2026  
**Rama:** `research/espana-2045-validation-v1`  
**Estado:** marco de trabajo; no sustituye evaluación ambiental ni autorización administrativa.  
**Prompt aplicado:** `08_TERRITORIAL_AND_GIS_ANALYST.md`, `07_LEGAL_POLICY_AND_GOVERNANCE_REVIEWER.md`

---

## 1. Objetivo y alcance

Definir el protocolo para el cribado territorial de las 18 instalaciones del catálogo ESPAÑA 2045, cartografiar capas de restricciones y recursos, validar emplazamientos candidatos, y elaborar la matriz de competencias y ruta de permisos.

**Instalaciones del catálogo (IDS heredados):**
01 Electrólisis H₂, 02 Desalación/potabilización, 03 Biomasa/astillas, 04 Acuicultura/criadero, 05 Astillero offshore, 06 Microred/baterías, 08 Industria verde, 10 Mina reutilizada/almacenamiento, 12 Biorrefinería algas/CO₂, 17 Puerto H₂/repostaje, 23 Energía azul PRO/minerales, 24 FPV/agrivoltaica/WEC, 26 Gasificación/CHP/calor/CO₂, 28 Estabilización red, 29 Almacenamiento tampón H₂, 31 Baterías larga duración, 33 Bompeo hidráulico, 36 Microgeneración descentralizada.

---

## 2. Reglas de cribado territorial (prompt 08)

| Regla | Descripción |
|-------|-------------|
| CRS uniforme | Todas las capas y coordenadas en EPSG:25830 (ETRS89 / UTM zona 30N) para análisis peninsular; EPSG:4326 para intercambio de coordenadas brutas. |
| Capas de restricción excluyentes | Red Natura 2000 (ZEC/ZEPA), costas (dominio público marítimo-terrestre), espacios protegidos, zonas de riesgo elevado (inundación, incendio, sequía severa), patrimonio, zonas militares. |
| Capas de restricción condicionantes | Red eléctrica (proximidad a subestación/línea), carreteras y puertos (acceso), ordenación del territorio y urbanismo (suelo compatible), acuíferos y masas de agua (disponibilidad), biodiversidad y hábitats. |
| Capas de recurso | Potencial solar (GHI/DNI, AEMET), eólico (velocidad, AEMET/REE), hídrico (caudales, MITECO/confederaciones), biomasa (superficie forestal/agrícola, MAPA), salinidad y profundidad (costas, puertos), geología (cavidades, minas). |
| Superposición (overlay) | Cada emplazamiento candidato debe ser evaluado contra todas las capas simultáneamente; una restricción excluyente descarta el emplazamiento sin excepción. |
| Incertidumbre declarada | Cada dato territorial debe llevar fuente, fecha, escala, CRS y nivel de confianza. No presentar hipótesis cartográficas como hechos. |
| Alternativas | Cada instalación debe tener al menos dos emplazamientos alternativos documentados para evitar dependencia de un único sitio. |

---

## 3. Capas cartográficas necesarias e inventario

| Capa | Tipo | Fuente preferente | Escala/Resolución | Estado | Fecha acceso |
|------|------|-------------------|-------------------|--------|--------------|
| Red Natura 2000 (ZEC/ZEPA) | Restricción excluyente | MITECO / EEA (Natura 2000 viewer) | 1:25.000 | Pendiente | — |
| Dominio público marítimo-terrestre (costas) | Restricción excluyente | MITECO, Dirección General de la Costa | 1:5.000 | Pendiente | — |
| Espacios protegidos nacionales | Restricción excluyente | MITECO, Red de Espacios Naturales Protegidos | 1:25.000 | Pendiente | — |
| Zonas de riesgo inundación | Restricción excluyente/condicionante | MITECO, Sistema Nacional de Cartografía de Zonas Inundables | 1:5.000 | Pendiente | — |
| Zonas de riesgo incendio | Restricción condicionante | MAPA, MITECO | 1:25.000 | Pendiente | — |
| Red eléctrica de transporte (REE) | Restricción condicionante / recurso | REE, MITECO | 1:50.000 | Pendiente | — |
| Subestaciones y nodos de conexión | Recurso / restricción condicionante | REE | Puntual | Pendiente | — |
| Red de carreteras y puertos | Recurso / acceso | MITMA, MITECO | 1:50.000 | Pendiente | — |
| Ordenación del territorio y urbanismo | Restricción condicionante | CCAA, municipios | Variable | Pendiente | — |
| Masas de agua y acuíferos | Restricción condicionante / recurso | MITECO, confederaciones de cuenca | 1:25.000 | Pendiente | — |
| Potencial solar (GHI/DNI) | Recurso | AEMET, SARA, Solargis | 1 km² / horaria | Pendiente | — |
| Potencial eólico | Recurso | AEMET, IDAE, REE | 1 km² / horaria | Pendiente | — |
| Superficie forestal y agraria (biomasa) | Recurso | MAPA, SIGPAC | Parcela | Pendiente | — |
| Geología y cavidades mineras | Recurso / restricción | IGME, MITMA | 1:50.000 | Pendiente | — |
| Salinidad y profundidad costera | Recurso (desalación, PRO) | MITECO, puertos | Variable | Pendiente | — |

**Estado actual:** Todas las capas están pendientes de descarga y validación. No hay datos cartográficos oficiales disponibles en el entorno de trabajo.

---

## 4. Emplazamientos candidatos por instalación (plantilla)

Cada instalación debe tener al menos dos emplazamientos alternativos con la siguiente ficha:

| Campo | Descripción |
|-------|-------------|
| Instalación | ID y nombre (ej. 01 Electrólisis H₂) |
| Emplazamiento | Nombre descriptivo (ej. Puerto de Huelva — muelle sur) |
| Coordenadas | Lat/Lon (EPSG:4326) y UTM (EPSG:25830) |
| Superficie | ha o m² disponibles |
| Potencial de recurso | kWh/m²/día (solar), m/s (eólico), hm³/año (agua), etc. |
| Restricciones excluyentes | Red Natura, costas, espacios protegidos, inundación, etc. |
| Restricciones condicionantes | Red eléctrica, acceso, urbanismo, acuíferos, biodiversidad |
| Permisos requeridos | Evaluación ambiental, agua, costas, industria, seguridad, conexión |
| Organismo competente | MITECO, confederación, puerto, CCAA, municipio, etc. |
| Estado de validación | Hipótesis / candidato / validado / descartado |
| Alternativa | ID del emplazamiento alternativo |

**Estado actual:** Ningún emplazamiento tiene coordenadas validadas. Las regiones y nodos portuarios del catálogo son hipótesis iniciales.

---

## 5. Matriz de competencias por familia de instalación (prompt 07)

| Familia de instalación | Norma | Artículo | Organismo competente | Procedimiento | Plazo estimado | Asesoría pendiente |
|------------------------|-------|----------|----------------------|---------------|----------------|-------------------|
| Electrólisis H₂ | Ley 24/2013 Sector Eléctrico | Acceso y conexión | REE / CNMC | Solicitud de acceso | 3–6 meses | Sí |
| Desalación SWRO | TR Ley de Aguas (RD Legislativo 1/2001) | Captación y vertido | MITECO / Confederación | Concesión de aguas | 6–12 meses | Sí |
| Acuicultura | Ley 5/2023 pesca sostenible | Autorización acuicultura | MAPA / CCAA | Concesión de zonas | 6–18 meses | Sí |
| Astillero offshore | Ley de Costas / Puertos del Estado | Concesión puerto | Autoridad Portuaria | Concesión de dominio | 12–24 meses | Sí |
| Bompeo hidráulico | TR Ley de Aguas / Evaluación ambiental | Embalse y salto | Confederación / MITECO | DIA + concesión | 12–24 meses | Sí |
| Industria verde | Ley 21/2013 evaluación ambiental | IPPC / Autorización integrada | CCAA / MITECO | AIA | 12–24 meses | Sí |
| Almacenamiento H₂ | Normativa seguridad industrial / ATEX | Seguridad de proceso | Industria / CCAA | Licencia de actividad | 6–12 meses | Sí |

**Nota:** Esta matriz es un borrador inicial. Debe ser completada y revisada por LEG-01 (análisis legal especializado).

---

## 6. Ruta de permisos por emplazamiento candidato

Para cada emplazamiento validado, se debe definir:

1. **Evaluación ambiental:** ¿Requiere EIA (evaluación de impacto ambiental) o simple declaración responsable? ¿Ámbito (estatal o autonómico)?
2. **Autorizaciones de agua:** Captación, vertido, concesión de dominio público hidráulico, salmuera.
3. **Dominio público marítimo-terrestre:** Si hay componente costero o portuario.
4. **Ordenación del territorio y urbanismo:** Compatibilidad de suelo, licencia de obras, calificación urbanística.
5. **Conexión a red:** Acceso y conexión a red de transporte/distribución (REE, CNMC).
6. **Seguridad industrial:** ATEX, equipos a presión, almacenamiento de sustancias peligrosas.
7. **Plazos y coste:** Estimación de tiempo y coste por permiso, con incertidumbre declarada.

---

## 7. Decisión GIS-01

**Puerta GIS-01: Pendiente de apertura.**

Condiciones para aprobar GIS-01:
1. Protocolo de cribado territorial definido (este documento).
2. Inventario de capas cartográficas con fuente, fecha, CRS y limitaciones.
3. Cada una de las 18 instalaciones tiene al menos dos emplazamientos candidatos con coordenadas, superficie, potencial y restricciones.
4. Matriz de competencias por familia de instalación con norma, artículo, organismo, procedimiento, plazo.
5. Ruta de permisos definida por emplazamiento candidato.
6. Ningún emplazamiento presentado como definitivo sin estudios de impacto ambiental.
7. Ninguna coordenada o capa fabricada; todas con fuente declarada.

**Siguiente puerta tras GIS-01:** LEG-01 (Jurídico) — revisión de matriz de competencias, normas y competencia institucional.

**Dependencia para G2/G3:** GIS-01 debe entregar coordenadas, potencial de recurso y restricciones por emplazamiento antes de que G2 pueda completar balances horarios con datos reales y G3 pueda construir el modelo financiero con emplazamientos validados.

---

## 8. Archivos asociados

- `docs/research/task-briefs/GIS-01-task-brief.md` — task brief de esta puerta
- `docs/research/ENG-01-AUDITORIA-INGENIERIA.md` — balances físicos (requiere emplazamientos de GIS-01)
- `docs/research/G2-01-PROTOCOLO-HORARIO-8760.md` — balances horarios (requiere GIS-01)
- `docs/book/anexos/E-marco-legal.md` — marco legal de referencia (E.1 a E.9)
