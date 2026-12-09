#!/usr/bin/env python3
"""GIS-01 — Overlay secuencial directo para ESPAÑA 2045.

Ejecuta el cribado territorial con las capas disponibles:
- Red Natura 2000 (excluyente)
- Subestaciones REE (recurso: proximidad < 5 km)

Instalaciones candidatas: 18 puntos hipotéticos (pendiente validación con datos reales).

Ejecutar: py scripts/gis-01-overlay-directo.py
"""

import json
from pathlib import Path

import geopandas as gpd

ROOT = Path(__file__).resolve().parents[1]
LAYERS_DIR = ROOT / "docs/research/gis-01-data/layers"
OUTPUT_DIR = ROOT / "docs/research/gis-01-data/resultados"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CRS_TRABAJO = "EPSG:25830"


def cargar_capa(ruta, nombre):
    """Carga una capa GeoJSON y la reproyecta a EPSG:25830."""
    gdf = gpd.read_file(ruta)
    if gdf.crs is None:
        gdf = gdf.set_crs("EPSG:4326")
    if str(gdf.crs) != CRS_TRABAJO:
        gdf = gdf.to_crs(CRS_TRABAJO)
    print(f"  Capa cargada: {nombre} ({len(gdf)} features, CRS={gdf.crs})")
    return gdf


def main():
    print("=" * 80)
    print("GIS-01 — Overlay Secuencial Directo (capas disponibles)")
    print("=" * 80)

    # 1. Cargar instalaciones candidatas
    inst_path = ROOT / "docs/research/gis-01-data/instalaciones_candidatas.geojson"
    instalaciones = gpd.read_file(inst_path)
    if instalaciones.crs is None:
        instalaciones = instalaciones.set_crs("EPSG:4326")
    instalaciones = instalaciones.to_crs(CRS_TRABAJO)
    print(f"Instalaciones candidatas: {len(instalaciones)}")
    print()

    # 2. Cargar capas de restricción
    capas = {}

    # Red Natura 2000 (excluyente)
    rn2000_path = LAYERS_DIR / "rn2000" / "Es_Lic_SCI_Zepa_SPA_Medalpatl_202412.geojson"
    if rn2000_path.exists():
        capas["rn2000"] = cargar_capa(rn2000_path, "Red Natura 2000")
    else:
        print(f"ADVERTENCIA: No se encontró {rn2000_path}")

    # Subestaciones REE (recurso: proximidad < 5 km)
    ree_path = LAYERS_DIR / "ree_subestaciones_capacidad.geojson"
    if ree_path.exists():
        capas["ree_subestaciones"] = cargar_capa(ree_path, "Subestaciones REE")
    else:
        print(f"ADVERTENCIA: No se encontró {ree_path}")

    # 3. Overlay secuencial
    resultado = instalaciones.copy()
    resultado["estado_validacion"] = "Candidato"
    resultado["restricciones_detectadas"] = ""

    # Paso 1: Red Natura 2000 (excluyente)
    if "rn2000" in capas:
        intersecta = resultado.sjoin(capas["rn2000"], how="inner", predicate="intersects")
        if len(intersecta) > 0:
            ids_desc = intersecta.index.unique()
            resultado.loc[ids_desc, "estado_validacion"] = "Descartado"
            resultado.loc[ids_desc, "restricciones_detectadas"] += "Red Natura 2000 (excluyente); "
        print(f"Paso 1 - Red Natura 2000: {len(ids_desc)} descartadas por intersección")

    # Paso 2: Subestaciones REE (proximidad < 5 km = recurso favorable)
    if "ree_subestaciones" in capas:
        # Buffer de 5 km alrededor de subestaciones
        sub_5km = capas["ree_subestaciones"].copy()
        sub_5km["geometry"] = sub_5km.geometry.buffer(5000)  # metros en EPSG:25830
        cerca = resultado[resultado["estado_validacion"] == "Candidato"].sjoin(
            sub_5km, how="inner", predicate="intersects"
        )
        ids_cerca = cerca.index.unique()
        resultado.loc[ids_cerca, "restricciones_detectadas"] += "Cerca subestación REE (<5 km); "
        print(f"Paso 2 - Subestaciones REE: {len(ids_cerca)} instalaciones cerca de red (<5 km)")

    # 4. Guardar resultado
    salida = OUTPUT_DIR / "emplazamientos_validados_directo.geojson"
    resultado.to_file(salida, driver="GeoJSON")
    print(f"\nResultado guardado en: {salida}")

    # 5. Resumen
    total = len(resultado)
    validos = len(resultado[resultado["estado_validacion"] == "Candidato"])
    descartados = len(resultado[resultado["estado_validacion"] == "Descartado"])

    print("\nRESUMEN:")
    print(f"  Total evaluadas: {total}")
    print(f"  Válidas (sin restricciones excluyentes): {validos}")
    print(f"  Descartadas (Red Natura 2000): {descartados}")

    print("\nDetalle por instalación:")
    for _, row in resultado.iterrows():
        print(f"  {row['id_instalacion']} - {row['nombre']}: {row['estado_validacion']}")
        if row['restricciones_detectadas']:
            print(f"    Restricciones: {row['restricciones_detectadas']}")

    print("\nNOTA: Las capas ENP, costas, zonas inundables, demarcaciones hidrográficas")
    print("y zonas vulnerables a nitratos aún no están descargadas. El análisis")
    print("se completará cuando se disponga de esas capas.")

    print("\nPRÓXIMO PASO: Registrar emplazamientos válidos en")
    print("  docs/research/GIS-01-EMPLACAMIENTOS-VALIDADOS.md")


if __name__ == "__main__":
    main()
