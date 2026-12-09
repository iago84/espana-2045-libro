#!/usr/bin/env python3
"""GIS-01 — Overlay secuencial de cribado territorial para ESPAÑA 2045.

Ejecuta el protocolo de 8 pasos definido en docs/research/GIS-01-EMPLACAMIENTOS-CANDIDATOS.md.
Requiere: geopandas, shapely, pyproj instalados + capas descargadas en docs/research/gis-01-data/layers.

Ejecutar: py scripts/gis-01-overlay-secuencial.py

ADVERTENCIA: No se ejecutará sin herramientas GIS instaladas y capas descargadas.
"""

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
LAYERS_DIR = ROOT / "docs/research/gis-01-data/layers"
OUTPUT_DIR = ROOT / "docs/research/gis-01-data/resultados"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CRS_TRABAJO = "EPSG:25830"  # ETRS89 / UTM zona 30N
CRS_INTERCAMBIO = "EPSG:4326"  # WGS84 para coordenadas brutas

# Capas necesarias (clave -> archivo esperado en layers/)
CAPAS_REQUERIDAS = {
    "rn2000": "Red Natura 2000 (ZEC/ZEPA) - RESTRICCIÓN EXCLUYENTE",
    "enp": "Espacios Naturales Protegidos - RESTRICCIÓN EXCLUYENTE",
    "dptm": "Dominio Público Marítimo-Terrestre - RESTRICCIÓN EXCLUYENTE/CONDICIONANTE",
    "zonas_inundables": "Zonas inundables - RESTRICCIÓN EXCLUYENTE/CONDICIONANTE",
    "ree_subestaciones": "Subestaciones REE - RECURSO/CONDICIONANTE",
    "ree_circuitos": "Circuitos REE - CONDICIONANTE",
    "demarcaciones_hg": "Demarcaciones hidrográficas - CONDICIONANTE",
    "zonas_nitratos": "Zonas vulnerables a nitratos - CONDICIONANTE",
}

# Patrones alternativos de nombre de archivo para cada clave (para capas descargadas
# con nombres originales de la fuente oficial)
CAPAS_ALIAS = {
    "rn2000": ["rn2000", "sci", "zepa", "spa", "medalpatl"],
    "enp": ["enp", "espacios_naturales"],
    "dptm": ["dptm", "costas", "dominio_publico"],
    "zonas_inundables": ["inundables", "inundacion", "zona_inundable"],
    "ree_subestaciones": ["ree_subestaciones", "set_ree", "subestaciones"],
    "ree_circuitos": ["ree_circuitos", "circuitos"],
    "demarcaciones_hg": ["demarcaciones", "hidrograficas", "masas_agua"],
    "zonas_nitratos": ["nitratos", "zonas_vulnerables"],
}


def verificar_capas():
    """Verifica qué capas están disponibles en layers/."""
    faltantes = []
    disponibles = []
    for clave, descripcion in CAPAS_REQUERIDAS.items():
        # Buscar cualquier archivo que contenga la clave o sus alias en su nombre
        patrones = [clave.lower()] + [a.lower() for a in CAPAS_ALIAS.get(clave, [])]
        matches = [f for f in LAYERS_DIR.iterdir()
                   if any(p in f.name.lower() for p in patrones)]
        if matches:
            disponibles.append(f"{clave} ({descripcion})")
        else:
            faltantes.append(f"{clave} ({descripcion})")
    print("CAPAS DISPONIBLES:")
    for d in disponibles:
        print(f"  OK: {d}")
    if faltantes:
        print("\nCAPAS NO DISPONIBLES (se omitirán en el overlay):")
        for f in faltantes:
            print(f"  - {f}")
        print("\nPara descargarlas: scripts/gis-01-descargar-capas.py --listar")
    return True  # No bloquear: se puede ejecutar con las capas disponibles


def reproject_a_25830(gdf):
    """Reprojeta un GeoDataFrame a EPSG:25830 si no lo está ya."""
    if gdf.crs is None:
        print("ADVERTENCIA: Capa sin CRS definido. Asumiendo EPSG:4326.")
        gdf = gdf.set_crs(CRS_INTERCAMBIO)
    if str(gdf.crs) != CRS_TRABAJO:
        gdf = gdf.to_crs(CRS_TRABAJO)
    return gdf


def overlay_secuencial(instalaciones_gdf, capas):
    """
    Ejecuta el overlay secuencial de 8 pasos.
    
    Devuelve un GeoDataFrame con las instalaciones que superan todas las restricciones,
    más una columna 'estado_validacion' y 'restricciones_detectadas'.
    """
    resultado = instalaciones_gdf.copy()
    resultado["estado_validacion"] = "Candidato"
    resultado["restricciones_detectadas"] = ""

    # Paso 1: Red Natura 2000 (excluyente)
    if "rn2000" in capas:
        intersecta_rn2000 = resultado.sjoin(capas["rn2000"], how="inner", predicate="intersects")
        if len(intersecta_rn2000) > 0:
            ids_descartados = intersecta_rn2000.index.unique()
            resultado.loc[ids_descartados, "estado_validacion"] = "Descartado"
            resultado.loc[ids_descartados, "restricciones_detectadas"] += "Red Natura 2000; "

    # Paso 2: Espacios Naturales Protegidos (excluyente)
    if "enp" in capas:
        intersecta_enp = resultado[resultado["estado_validacion"] == "Candidato"].sjoin(
            capas["enp"], how="inner", predicate="intersects"
        )
        if len(intersecta_enp) > 0:
            ids_descartados = intersecta_enp.index.unique()
            resultado.loc[ids_descartados, "estado_validacion"] = "Descartado"
            resultado.loc[ids_descartados, "restricciones_detectadas"] += "Espacios Naturales Protegidos; "

    # Paso 3: Dominio Público Marítimo-Terrestre (excluyente/condicionante)
    if "dptm" in capas:
        intersecta_dptm = resultado[resultado["estado_validacion"] == "Candidato"].sjoin(
            capas["dptm"], how="inner", predicate="intersects"
        )
        if len(intersecta_dptm) > 0:
            ids_condicionados = intersecta_dptm.index.unique()
            resultado.loc[ids_condicionados, "estado_validacion"] = "Condicionado (Costas)"
            resultado.loc[ids_condicionados, "restricciones_detectadas"] += "Dominio Público Marítimo-Terrestre; "

    # Paso 4: Zonas inundables (excluyente/condicionante)
    if "zonas_inundables" in capas:
        intersecta_inundables = resultado[resultado["estado_validacion"] == "Candidato"].sjoin(
            capas["zonas_inundables"], how="inner", predicate="intersects"
        )
        if len(intersecta_inundables) > 0:
            ids_condicionados = intersecta_inundables.index.unique()
            resultado.loc[ids_condicionados, "estado_validacion"] = "Condicionado (Inundación)"
            resultado.loc[ids_condicionados, "restricciones_detectadas"] += "Zonas inundables; "

    # Paso 5: Red Eléctrica (recurso/condicionante - proximity < 5 km)
    if "ree_subestaciones" in capas:
        # Buffer de 5 km alrededor de subestaciones
        subestaciones_5km = capas["ree_subestaciones"].copy()
        subestaciones_5km["geometry"] = subestaciones_5km.geometry.buffer(5000)  # 5 km en metros (EPSG:25830)
        cerca_red = resultado[resultado["estado_validacion"] == "Candidato"].sjoin(
            subestaciones_5km, how="inner", predicate="intersects"
        )
        ids_cerca_red = cerca_red.index.unique()
        resultado.loc[ids_cerca_red, "restricciones_detectadas"] += "Cerca red eléctrica (<5 km); "

    # Paso 6: Demarcaciones hidrográficas (condicionante)
    if "demarcaciones_hg" in capas:
        intersecta_dh = resultado[resultado["estado_validacion"] == "Candidato"].sjoin(
            capas["demarcaciones_hg"], how="inner", predicate="intersects"
        )
        if len(intersecta_dh) > 0:
            ids_dh = intersecta_dh.index.unique()
            resultado.loc[ids_dh, "restricciones_detectadas"] += "Demarcación hidrográfica; "

    # Paso 7: Zonas vulnerables a nitratos (condicionante)
    if "zonas_nitratos" in capas:
        intersecta_nitratos = resultado[resultado["estado_validacion"] == "Candidato"].sjoin(
            capas["zonas_nitratos"], how="inner", predicate="intersects"
        )
        if len(intersecta_nitratos) > 0:
            ids_nitratos = intersecta_nitratos.index.unique()
            resultado.loc[ids_nitratos, "restricciones_detectadas"] += "Zona vulnerable a nitratos; "

    # Paso 8: Ordenación del territorio y urbanismo (condicionante - pendiente datos CCAA)
    # No se implementa automáticamente sin datos CCAA. Se deja como revisión manual.

    return resultado


def main():
    parser = argparse.ArgumentParser(description="Overlay secuencial GIS-01")
    parser.add_argument("--instalaciones", type=str, required=True,
                        help="Archivo GeoJSON/SHP con las 18 instalaciones candidatas")
    parser.add_argument("--salida", type=str, default="emplazamientos_validados.geojson",
                        help="Nombre del archivo de salida")
    args = parser.parse_args()

    print("=" * 80)
    print("GIS-01 — Overlay Secuencial de Cribado Territorial")
    print("=" * 80)

    # Verificar capas
    if not verificar_capas():
        sys.exit(1)

    # Cargar instalaciones candidatas
    instalaciones_path = Path(args.instalaciones)
    if not instalaciones_path.exists():
        print(f"ERROR: Archivo de instalaciones no encontrado: {instalaciones_path}")
        print("Crea primero un archivo con las 18 instalaciones candidatas (puntos con coordenadas EPSG:4326 o EPSG:25830).")
        sys.exit(1)

    try:
        import geopandas as gpd
    except ImportError:
        print("ERROR: geopandas no está instalado. Instala con: pip install geopandas")
        sys.exit(1)

    try:
        instalaciones = gpd.read_file(instalaciones_path)
    except Exception as e:
        print(f"ERROR leyendo archivo de instalaciones: {e}")
        sys.exit(1)

    instalaciones = reproject_a_25830(instalaciones)

    # Cargar capas de restricción
    capas = {}
    for clave in CAPAS_REQUERIDAS:
        # Buscar archivos que contengan la clave o sus alias en su nombre
        patrones = [clave.lower()] + [a.lower() for a in CAPAS_ALIAS.get(clave, [])]
        matches = []
        for f in LAYERS_DIR.rglob("*"):
            if f.is_file() and any(p in f.name.lower() for p in patrones):
                matches.append(f)
        # Para rn2000, preferir el archivo de la peninsula (contiene "medalpatl")
        if clave == "rn2000":
            matches_peninsula = [f for f in matches if "medalpatl" in f.name.lower()]
            if matches_peninsula:
                matches = matches_peninsula
        if matches:
            try:
                gdf = gpd.read_file(matches[0])
                capas[clave] = reproject_a_25830(gdf)
                print(f"Capa cargada: {clave} ({len(gdf)} features) de {matches[0].name}")
            except Exception as e:
                # Intentar con driver GeoJSON explícito
                try:
                    gdf = gpd.read_file(matches[0], driver="GeoJSON")
                    capas[clave] = reproject_a_25830(gdf)
                    print(f"Capa cargada: {clave} ({len(gdf)} features) de {matches[0].name} (driver GeoJSON)")
                except Exception as e2:
                    print(f"ADVERTENCIA: No se pudo cargar {clave}: {e2}")

    # Ejecutar overlay
    resultado = overlay_secuencial(instalaciones, capas)

    # Guardar resultado
    salida_path = OUTPUT_DIR / args.salida
    resultado.to_file(salida_path, driver="GeoJSON")
    print(f"\nResultado guardado en: {salida_path}")

    # Resumen
    total = len(resultado)
    validos = len(resultado[resultado["estado_validacion"] == "Candidato"])
    descartados = len(resultado[resultado["estado_validacion"] == "Descartado"])
    condicionados = len(resultado[resultado["estado_validacion"].str.contains("Condicionado", na=False)])

    print("\nRESUMEN:")
    print(f"  Total instalaciones evaluadas: {total}")
    print(f"  Válidos (sin restricciones excluyentes): {validos}")
    print(f"  Descartados (restricción excluyente): {descartados}")
    print(f"  Condicionados (requieren permiso especial): {condicionados}")

    print("\nPRÓXIMO PASO: Revisar resultados y registrar emplazamientos válidos en")
    print("  docs/research/GIS-01-EMPLACAMIENTOS-CANDIDATOS.md (plantilla de registro)")


if __name__ == "__main__":
    main()
