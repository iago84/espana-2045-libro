#!/usr/bin/env python3
"""Lightweight consistency checks for the ESPAÑA 2045 editorial repository."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "technical/plants/catalog-index.json"
CATALOG = ROOT / "CATALOGO_PANTAS_GENERADORAS.md"
PROMPT = ROOT / "PROMPT_GPT_PLANTAS_GENERADORAS.md"
ARCH = ROOT / "modulos/00_INDICE_Y_ARQUITECTURA.md"


def main() -> int:
    errors: list[str] = []
    manifest = json.loads(INDEX.read_text(encoding="utf-8"))
    ids = [item["id"] for item in manifest["items"]]
    if len(ids) != len(set(ids)):
        errors.append("Duplicate installation identifiers in catalog-index.json")
    if manifest.get("count") != len(ids):
        errors.append("Manifest count does not match item count")

    catalog = CATALOG.read_text(encoding="utf-8")
    catalog_ids = re.findall(r"^##\s+(\d{2})\s+·", catalog, flags=re.MULTILINE)
    if catalog_ids != ids:
        errors.append(f"Catalog headings differ from manifest: headings={catalog_ids}, manifest={ids}")

    prompt = PROMPT.read_text(encoding="utf-8")
    if re.search(r"19\s+(?:plantas|instalaciones)", prompt, flags=re.IGNORECASE):
        errors.append("Prompt still claims 19 plants/installations; reconcile with the 18 enumerated IDs")

    architecture = ARCH.read_text(encoding="utf-8")
    module_files = sorted((ROOT / "modulos").glob("[0-9][0-9]_MODULO_*.md"))
    if len(module_files) != 11:
        errors.append(f"Expected 11 current module files, found {len(module_files)}")
    if "5 Partes y 11 Módulos" not in architecture:
        errors.append("Architecture index should explicitly declare the observed 5-part / 11-module baseline")

    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"VALIDATION OK: {len(module_files)} modules, {len(ids)} installation entries.")
    print("Note: this validates repository consistency only, not scientific or economic correctness.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
