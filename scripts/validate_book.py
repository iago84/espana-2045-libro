#!/usr/bin/env python3
"""Structural quality gates for the ESPAÑA 2045 editorial repository.

This validator checks structure, manifests, inventory consistency and generated
artifacts. It does not certify scientific claims, technical feasibility, legal
compliance, financial viability, external review, or print readiness.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLANT_INDEX = ROOT / "technical/plants/catalog-index.json"
CATALOG = ROOT / "docs/archive/legacy/CATALOGO_PANTAS_GENERADORAS.md"
PROMPT = ROOT / "docs/archive/legacy/PROMPT_GPT_PLANTAS_GENERADORAS.md"
ARCH = ROOT / "modulos/00_INDICE_Y_ARQUITECTURA.md"
BOOK = ROOT / "ESPANA_2045_LIBRO_COMPLETO.md"
SPEC = ROOT / "ESPANA_2045_spec_maquetacion.json"
CONTENT_MANIFEST = ROOT / "docs/architecture/CONTENT_MANIFEST.md"
ROADMAP = ROOT / "docs/ROADMAP_EDITORIAL.md"
CLAIMS = ROOT / "technical/reviews/CLAIMS_REGISTER.md"
FACT_CHECK = ROOT / "docs/audit/INITIAL_FACT_CHECK_2026-12.md"
README = ROOT / "README.md"
EDITORIAL_INDEX = ROOT / "docs/book/INDEX.md"
SECTIONS_MANIFEST = ROOT / "docs/book/sections_manifest.json"
INSTALLATIONS_DIR = ROOT / "docs/book/technical-installations"
INSTALLATIONS_INDEX = INSTALLATIONS_DIR / "INDEX.md"


def read(path: Path, errors: list[str]) -> str:
    if not path.is_file():
        errors.append(f"Required file missing: {path.relative_to(ROOT)}")
        return ""
    return path.read_text(encoding="utf-8")


def load_json(path: Path, errors: list[str], label: str):
    raw = read(path, errors)
    if not raw:
        return None
    try:
        return json.loads(raw)
    except json.JSONDecodeError as exc:
        errors.append(f"Invalid JSON in {label}: {exc}")
        return None


def validate_installation_catalog(errors: list[str]) -> list[str]:
    inventory = load_json(PLANT_INDEX, errors, "plant inventory")
    if not isinstance(inventory, dict):
        return []
    items = inventory.get("items")
    if not isinstance(items, list):
        errors.append("Plant inventory must contain an 'items' list")
        return []
    ids = [str(item.get("id")) for item in items if isinstance(item, dict)]
    if len(ids) != len(items):
        errors.append("Malformed item in plant inventory")
    if len(ids) != len(set(ids)):
        errors.append("Duplicate installation identifiers in catalog-index.json")
    if inventory.get("count") != len(ids):
        errors.append("Plant inventory count does not match item count")

    catalog = read(CATALOG, errors)
    if catalog:
        catalog_ids = re.findall(r"^##\s+(\d{2})\s+·", catalog, flags=re.MULTILINE)
        if catalog_ids != ids:
            errors.append(f"Catalog headings differ from manifest: headings={catalog_ids}, manifest={ids}")

    if INSTALLATIONS_DIR.is_dir():
        fiche_paths = sorted(p for p in INSTALLATIONS_DIR.glob("*.md") if p.name != "INDEX.md")
    else:
        fiche_paths = []
    if len(fiche_paths) != len(ids):
        errors.append(f"Expected {len(ids)} individual installation fiches, found {len(fiche_paths)}")
    if not INSTALLATIONS_INDEX.is_file():
        errors.append("Missing installation fiches index")
    else:
        index_text = INSTALLATIONS_INDEX.read_text(encoding="utf-8")
        for path in fiche_paths:
            if path.name not in index_text:
                errors.append(f"Installation fiche is not indexed: {path.name}")
            if len(path.read_text(encoding="utf-8").strip()) < 250:
                errors.append(f"Installation fiche appears incomplete: {path.name}")
    return ids


def validate_sections_manifest(errors: list[str]) -> tuple[list[dict], int]:
    manifest = load_json(SECTIONS_MANIFEST, errors, "canonical 30-section manifest")
    if not isinstance(manifest, dict):
        return [], 0
    parts = manifest.get("parts")
    if not isinstance(parts, list) or len(parts) != 6:
        errors.append(f"Expected six editorial parts, found {len(parts) if isinstance(parts, list) else 'invalid'}")
        return [], 0

    sections: list[dict] = []
    seen_ids: set[str] = set()
    seen_paths: set[str] = set()
    for part in parts:
        if not isinstance(part, dict) or not part.get("id") or not part.get("title"):
            errors.append("Every editorial part must have an id and title")
            continue
        entries = part.get("sections")
        if not isinstance(entries, list):
            errors.append(f"Part {part.get('id')} has no sections list")
            continue
        for section in entries:
            if not isinstance(section, dict):
                errors.append(f"Malformed section in part {part.get('id')}")
                continue
            section_id = str(section.get("id", ""))
            source_path = str(section.get("path", ""))
            if not section_id or not section.get("title") or not source_path:
                errors.append(f"Section in part {part.get('id')} is missing id, title or path")
                continue
            if section_id in seen_ids:
                errors.append(f"Duplicate editorial section ID: {section_id}")
            if source_path in seen_paths:
                errors.append(f"Duplicate editorial source path: {source_path}")
            seen_ids.add(section_id)
            seen_paths.add(source_path)
            sections.append(section)
            file_path = ROOT / source_path
            if not file_path.is_file():
                errors.append(f"Missing manuscript section: {source_path}")
            elif len(file_path.read_text(encoding="utf-8").strip()) < 80:
                errors.append(f"Manuscript section is empty or truncated: {source_path}")

    if len(sections) != 30:
        errors.append(f"Expected exactly 30 editorial sections, found {len(sections)}")
    if manifest.get("status") != "editorial_draft":
        errors.append("Canonical section manifest must remain marked editorial_draft")

    index = read(EDITORIAL_INDEX, errors)
    if index:
        for section in sections:
            if f"**{section['id']}" not in index:
                errors.append(f"Editorial index does not list section {section['id']}")
    return sections, len(parts)


def validate_generated_artifacts(errors: list[str], expected_sections: int) -> None:
    book = read(BOOK, errors)
    spec = load_json(SPEC, errors, "layout specification")
    if book:
        headings = re.findall(r"^###\s+([0-9]+\.[0-9]+|[A-F])\s+—", book, flags=re.MULTILINE)
        if len(headings) != expected_sections:
            errors.append(f"Generated manuscript should contain {expected_sections} section headings, found {len(headings)}")
        if len(headings) != len(set(headings)):
            errors.append("Generated manuscript contains duplicate section headings")
    if isinstance(spec, dict):
        parts = spec.get("partes")
        section_count = sum(len(part.get("poemas", [])) for part in parts if isinstance(part, dict)) if isinstance(parts, list) else 0
        if not isinstance(parts, list) or len(parts) != 6:
            errors.append(f"Expected six layout parts in JSON, found {len(parts) if isinstance(parts, list) else 'invalid'}")
        if section_count != expected_sections:
            errors.append(f"Expected {expected_sections} layout sections in JSON, found {section_count}")
        if not spec.get("autora") or not spec.get("editorial"):
            errors.append("Layout JSON has lost author or publisher metadata")
        all_sections = [item for part in parts if isinstance(part, dict) for item in part.get("poemas", [])]
        for item in all_sections:
            if not item.get("texto") or not item.get("texto_markdown") or not item.get("archivo_fuente"):
                errors.append(f"Generated layout section lacks text or source path: {item.get('titulo', '<untitled>')}")

    pump = ROOT / "docs/book/partes/parte-02/02-01-ciclo-fisico-y-balances.md"
    if pump.is_file():
        pump_text = pump.read_text(encoding="utf-8")
        if "31,2 MWh" in pump_text:
            errors.append("Pump example still contains the incorrect 31.2 MWh recovered-energy figure")
        if "21,3 MWh" not in pump_text:
            errors.append("Pump example does not contain the corrected 21.3 MWh energy figure")


def main() -> int:
    errors: list[str] = []
    plant_ids = validate_installation_catalog(errors)

    prompt = read(PROMPT, errors)
    if prompt and re.search(r"19\s+(?:plantas|instalaciones)", prompt, flags=re.IGNORECASE):
        errors.append("Prompt still claims 19 plants/installations; reconcile with the 18 enumerated IDs")

    module_files = sorted((ROOT / "modulos").glob("[0-9][0-9]_MODULO_*.md")) if (ROOT / "modulos").is_dir() else []
    architecture = read(ARCH, errors)
    if len(module_files) != 11:
        errors.append(f"Expected 11 inherited module files, found {len(module_files)}")
    if "5 Partes y 11 Módulos" not in architecture:
        errors.append("Architecture index should declare the inherited 5-part / 11-module baseline")

    sections, part_count = validate_sections_manifest(errors)
    validate_generated_artifacts(errors, len(sections))

    content_manifest = read(CONTENT_MANIFEST, errors)
    read(ROADMAP, errors)
    read(CLAIMS, errors)
    read(FACT_CHECK, errors)
    readme_text = read(README, errors)

    if content_manifest and ("6 partes / 30 secciones" not in content_manifest or "5 partes y 11 módulos" not in content_manifest):
        errors.append("Content manifest must document both inherited and canonical structural baselines")
    for link in (
        "docs/ROADMAP_EDITORIAL.md",
        "docs/architecture/CONTENT_MANIFEST.md",
        "technical/reviews/CLAIMS_REGISTER.md",
        "docs/audit/INITIAL_FACT_CHECK_2026-12.md",
        "docs/book/sections_manifest.json",
        "docs/book/technical-installations/INDEX.md",
        "scripts/build_book.py",
    ):
        if link not in readme_text:
            errors.append(f"README does not link to {link}")

    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    print("VALIDATION OK")
    print(f"- Inherited Markdown modules: {len(module_files)}")
    print(f"- Installation entries and fiches: {len(plant_ids)}")
    print(f"- Editorial parts and sections: {part_count} / {len(sections)}")
    print("- Generated manuscript and JSON: complete")
    print("NOTE: structural validation only; science, finance, law, external review and print preflight remain separate.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
