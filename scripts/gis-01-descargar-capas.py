#!/usr/bin/env python3
"""GIS-01 — Descarga de capas cartográficas oficiales para ESPAÑA 2045.

Descarga las capas necesarias para el análisis de cribado territorial.
Ejecutar: py scripts/gis-01-descargar-capas.py

Fuentes oficiales (todas de acceso público y gratuito):
- REE: Red Eléctrica de España (ArcGIS REST)
- MITECO: Ministerio para la Transición Ecológica (IDE)
- EEA: Agencia Europea de Medio Ambiente
"""

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
LAYERS_DIR = ROOT / "docs/research/gis-01-data/layers"
LAYERS_DIR.mkdir(parents=True, exist_ok=True)

CAPAS = {
    "ree_subestaciones": {
        "url": "https://georedservices.ree.es/arcgis_ags1/rest/services/WEBREE/Instalaciones_RdT_WEBREE/MapServer/3",
        "tipo": "arcgis_rest_layer",
        "descripcion": "Subestaciones de transporte REE",
        "nota": "Requiere consulta paginada (32000 registros, max 2000 por consulta)",
    },
    "ree_circuitos": {
        "url": "https://georedservices.ree.es/arcgis_ags1/rest/services/WEBREE/Instalaciones_RdT_WEBREE/MapServer/11",
        "tipo": "arcgis_rest_layer",
        "descripcion": "Circuitos de línea de transporte REE",
        "nota": "Líneas polilínea",
    },
    "ree_capacidad_set": {
        "url": "https://ky-datamart.kynegos.com/dataset/subestaciones-de-transporte",
        "tipo": "dataset",
        "descripcion": "Capacidad de acceso por subestación REE (datos KYNEGOS)",
        "formatos": ["CSV", "GeoJSON", "SHP"],
    },
    "rn2000_shp": {
        "url": "https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/servicios/banco-datos-naturaleza/3-rn2000/rn2000-shp.zip",
        "tipo": "zip",
        "descripcion": "Red Natura 2000 Shapefile (127 MB)",
        "nota": "Muy grande, requiere descarga y descompresión",
    },
    "rn2000_geojson": {
        "url": "https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/servicios/banco-datos-naturaleza/3-rn2000/rn2000-geojson.zip",
        "tipo": "zip",
        "descripcion": "Red Natura 2000 GeoJSON",
        "nota": "Muy grande, requiere descarga y descompresión",
    },
    "enp_shp": {
        "url": "https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/biodiversidad/enp.html",
        "tipo": "pagina_web",
        "descripcion": "Espacios Naturales Protegidos Shapefile (59,6 MB)",
        "nota": "Requiere navegación en página para obtener URL directa",
    },
    "rn2000_gml": {
        "url": "https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/servicios/banco-datos-naturaleza/3-rn2000/PS.RNATURA2000-GML.zip",
        "tipo": "zip",
        "descripcion": "Red Natura 2000 GML INSPIRE",
        "nota": "Formato GML, requiere conversión",
    },
    "eea_natura2000": {
        "url": "https://www.eea.europa.eu/en/datahub/datahubitem-view/6fc8ad2d-195d-40f4-bdec-576e7d1268e4",
        "tipo": "pagina_web",
        "descripcion": "Natura 2000 vector UE27 (EEA)",
        "nota": "Requiere navegación para obtener URL directa de descarga",
    },
    "costas_dptm": {
        "url": "https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/costas-medio-marino.html",
        "tipo": "pagina_web",
        "descripcion": "Dominio Público Marítimo-Terrestre y zonas inundables",
        "nota": "Requiere navegación en página para obtener URL directa",
    },
    "demarcaciones_hidrograficas": {
        "url": "https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/agua.html",
        "tipo": "pagina_web",
        "descripcion": "Demarcaciones hidrográficas y masas de agua",
        "nota": "Requiere navegación en página para obtener URL directa",
    },
    "zonas_vulnerables_nitratos": {
        "url": "https://www.miteco.gob.es/es/cartografia-y-sig/ide/descargas/agua.html",
        "tipo": "pagina_web",
        "descripcion": "Zonas vulnerables a nitratos",
        "nota": "Requiere navegación en página para obtener URL directa",
    },
    "spain_boundaries": {
        "url": "https://georedservices.ree.es/arcgis_ags1/rest/services/SpainBoundaries",
        "tipo": "arcgis_rest_service",
        "descripcion": "Límites territoriales España (REE)",
    },
}


def main():
    parser = argparse.ArgumentParser(description="Descargar capas GIS-01")
    parser.add_argument("--capa", type=str, help="Nombre de capa específica a descargar")
    parser.add_argument("--listar", action="store_true", help="Listar capas disponibles")
    args = parser.parse_args()

    if args.listar:
        print("Capas disponibles para GIS-01:")
        print("-" * 80)
        for nombre, info in CAPAS.items():
            print(f"  {nombre:<25} {info['descripcion']:<45} [{info['tipo']}]")
        return

    if args.capa:
        if args.capa not in CAPAS:
            print(f"ERROR: Capa '{args.capa}' no encontrada. Use --listar para ver opciones.")
            sys.exit(1)
        info = CAPAS[args.capa]
        print(f"Capa: {args.capa}")
        print(f"Descripción: {info['descripcion']}")
        print(f"Tipo: {info['tipo']}")
        print(f"URL: {info['url']}")
        print(f"Nota: {info.get('nota', '-')}")
        print("\nEsta capa requiere descarga manual o script adaptado a su tipo.")
        print("No se descargó automáticamente (tipo no soportado por este script).")
        return

    print("No se especificó --capa ni --listar. Use --listar para ver capas disponibles.")


if __name__ == "__main__":
    main()
