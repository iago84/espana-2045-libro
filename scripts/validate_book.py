#!/usr/bin/env python3
"""Structural quality gates for the ESPAÑA 2045 editorial repository.

This validator checks repository consistency only. It does not certify claims,
technical feasibility, legal compliance, or print readiness.
"""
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
BOOK = ROOT / "ESPANA_2045_LIBRO_COMPLETO.md"
SPEC = ROOT / "ESPANA_2045_spec_maquetacion.json"
CONTENT_MANIFEST = ROOT / "docs/architecture/CONTENT_MANIFEST.md"
ROADMAP = ROOT / "docs/ROADMAP_EDITORIAL.md"
CLAIMS = ROOT / "technical/reviews/CLAIMS_REGISTER.md"
FACT_CHECK = ROOT / "docs/audit/INITIAL_FACT_CHECK_2026-12.md"
README = ROOT / "README.md"


def read(path: Path, errors: list[str]) -> str:
    if not path.is_file():
        errors.append(f"Required file missing: {path.relative_to(ROOT)}")
        return ""
    return path.read_text(encoding="utf-8")


def main() -> int:
    errors: list[str] = []
    manifest_raw = read(INDEX, errors)
    catalog = read(CATALOG, errors)
    prompt = read(PROMPT, errors)
    architecture = read(ARCH, errors)
    read(BOOK, errors)
    spec_raw = read(SPEC, errors)
    content_manifest = read(CONTENT_MANIFEST, errors)
    read(ROADMAP, errors)
    read(CLAIMS, errors)
    read(FACT_CHECK, errors)
    read(README, errors)

    if manifest_raw:
        try:
            plant_manifest = json.loads(manifest_raw)
            items = plant_manifest["items"]
            ids = [str(item["id"]) for item in items]
            if len(ids) != len(set(ids)):
                errors.append("Duplicate installation identifiers in catalog-index.json")
            if plant_manifest.get("count") != len(ids):
                errors.append("Plant manifest count does not match item count")
        except (json.JSONDecodeError, KeyError, TypeError) as exc:
            errors.append(f"Invalid plant inventory manifest: {exc}")
            ids = []
    else:
        ids = []

    if catalog:
        catalog_ids = re.findall(r"^##\s+(\d{2})\s+·", catalog, flags=re.MULTILINE)
        if catalog_ids != ids:
            errors.append(f"Catalog headings differ from manifest: headings={catalog_ids}, manifest={ids}")

    if prompt and re.search(r"19\s+(?:plantas|instalaciones)", prompt, flags=re.IGNORECASE):
        errors.append("Prompt still claims 19 plants/installations; reconcile with the 18 enumerated IDs")

    module_files = sorted((ROOT / "modulos").glob("[0-9][0-9]_MODULO_*.md")) if (ROOT / "modulos").is_dir() else []
    if len(module_files) != 11:
        errors.append(f"Expected 11 current module files, found {len(module_files)}")
    if "5 Partes y 11 Módulos" not in architecture:
        errors.append("Architecture index should declare the observed 5-part / 11-module baseline")

    if spec_raw:
        try:
            spec = json.loads(spec_raw)
            parts = spec["partes"]
            section_count = sum(len(part.get("poemas", [])) for part in parts)
            if len(parts) != 6:
                errors.append(f"Expected 6 layout parts in JSON, found {len(parts)}")
            if section_count != 30:
                errors.append(f"Expected 30 layout sections in JSON, found {section_count}")
            section_ids = []
            for part in parts:
                for section in part.get("poemas", []):
                    match = re.match(r"^(\d+\.\d+)", section.get("titulo", ""))
                    if match:
                        section_ids.append(match.group(1))
            if len(section_ids) != len(set(section_ids)):
                errors.append("Duplicate numbered section identifiers in layout JSON")
        except (json.JSONDecodeError, KeyError, TypeError) as exc:
            errors.append(f"Invalid layout specification: {exc}")

    if content_manifest and ("6 partes / 30 secciones" not in content_manifest or "5 partes y 11 módulos" not in content_manifest):
        errors.append("Content manifest must document both current structural baselines")

    for link in (
        "docs/ROADMAP_EDITORIAL.md",
        "docs/architecture/CONTENT_MANIFEST.md",
        "technical/reviews/CLAIMS_REGISTER.md",
        "docs/audit/INITIAL_FACT_CHECK_2026-12.md",
    ):
        if link not in read(README, []):
            errors.append(f"README does not link to {link}")

    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    print("VALIDATION OK")
    print(f"- Markdown modules: {len(module_files)}")
    print(f"- Installation entries: {len(ids)}")
    print("- Layout specification: 6 parts / 30 sections")
    print("- Required audit and roadmap documents: present")
    print("NOTE: structural validation only; no scientific, financial, legal, or print certification.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
