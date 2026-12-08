#!/usr/bin/env python3
"""Build the ESPAÑA 2045 master manuscript and layout JSON from the canonical section manifest.

The builder preserves publication metadata from the existing layout JSON. It does not
validate the truth of claims, legal status, financial feasibility, or print readiness.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST = ROOT / "docs/book/sections_manifest.json"
DEFAULT_TEMPLATE = ROOT / "ESPANA_2045_spec_maquetacion.json"
DEFAULT_MARKDOWN = ROOT / "ESPANA_2045_LIBRO_COMPLETO.md"
DEFAULT_JSON = ROOT / "ESPANA_2045_spec_maquetacion.json"


class BuildError(Exception):
    """Raised when the source manifest or its section files are inconsistent."""


def load_manifest(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise BuildError(f"Cannot read section manifest {path}: {exc}") from exc

    parts = data.get("parts")
    if not isinstance(parts, list) or len(parts) != 6:
        raise BuildError("Canonical manifest must contain exactly six parts.")

    all_ids: list[str] = []
    all_paths: list[str] = []
    for part in parts:
        if not isinstance(part, dict) or not part.get("id") or not part.get("title"):
            raise BuildError("Every part requires an id and title.")
        sections = part.get("sections")
        if not isinstance(sections, list) or not sections:
            raise BuildError(f"Part {part.get('id')} has no sections.")
        for section in sections:
            required = ("id", "title", "path")
            if not isinstance(section, dict) or any(not section.get(key) for key in required):
                raise BuildError(f"Malformed section in part {part.get('id')}: {section!r}")
            all_ids.append(str(section["id"]))
            all_paths.append(str(section["path"]))

    if len(all_ids) != 30:
        raise BuildError(f"Expected 30 canonical sections, found {len(all_ids)}.")
    if len(all_ids) != len(set(all_ids)):
        raise BuildError("Duplicate section IDs in canonical manifest.")
    if len(all_paths) != len(set(all_paths)):
        raise BuildError("A source path is assigned to more than one section.")
    if data.get("status") != "editorial_draft":
        raise BuildError("Manifest status must remain 'editorial_draft'.")
    return data


def strip_editorial_comments(markdown: str) -> str:
    return re.sub(r"<!--.*?-->", "", markdown, flags=re.DOTALL).strip()


def section_body(markdown: str) -> str:
    """Remove the source H1 and demote subheadings below the canonical section heading."""
    text = strip_editorial_comments(markdown)
    lines = text.splitlines()
    output: list[str] = []
    removed_source_title = False
    for line in lines:
        if not removed_source_title and line.startswith("# "):
            removed_source_title = True
            continue
        if line.startswith("#### "):
            line = "#" + line
        elif line.startswith("### "):
            line = "#" + line
        output.append(line)
    return "\n".join(output).strip()


def markdown_to_text(markdown: str) -> str:
    """Create renderer-compatible plain text while retaining a Markdown field separately."""
    text = strip_editorial_comments(markdown)
    text = re.sub(r"(?m)^\s*\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)+\|?\s*$", "", text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1 (\2)", text)
    text = re.sub(r"(?m)^\s*#{1,6}\s*", "", text)
    text = re.sub(r"(?m)^\s*>\s?", "", text)
    text = re.sub(r"(?m)^\s*[-*+]\s+", "• ", text)
    text = re.sub(r"(?m)^\s*\d+[.)]\s+", "• ", text)
    text = re.sub(r"(?m)^\s*\|", "", text)
    text = text.replace("|", " ; ")
    text = re.sub(r"^\s*`{3,}[^\n]*\n|\n\s*`{3,}\s*$", "", text, flags=re.MULTILINE)
    text = text.replace("`", "")
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text, flags=re.DOTALL)
    text = re.sub(r"(?<!\*)\*(?!\*)(.*?)\*(?!\*)", r"\1", text, flags=re.DOTALL)
    text = re.sub(r"~~(.*?)~~", r"\1", text, flags=re.DOTALL)
    text = re.sub(r"(?m)^\s*-{3,}\s*$", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def read_section(root: Path, section: dict[str, Any]) -> str:
    path = root / section["path"]
    if not path.is_file():
        raise BuildError(f"Missing section file: {section['path']}")
    content = path.read_text(encoding="utf-8")
    if len(content.strip()) < 80:
        raise BuildError(f"Section appears empty or truncated: {section['path']}")
    return content


def build_markdown(root: Path, manifest: dict[str, Any]) -> str:
    lines = [
        "# ESPAÑA 2045: Soberanía material, arquitectura del poder y transición estratégica",
        "",
        "> **Estado editorial:** borrador consolidado para revisión. No constituye una propuesta oficial ni una edición validada para publicación.",
        "",
        "Este manuscrito se compila desde `docs/book/sections_manifest.json`. Las fuentes heredadas permanecen conservadas en sus rutas originales.",
        "",
    ]
    for part in manifest["parts"]:
        lines.extend([f"## {part['title']}", ""])
        for section in part["sections"]:
            original = read_section(root, section)
            body = section_body(original)
            lines.extend([f"### {section['id']} — {section['title']}", "", body, "", "---", ""])
    return "\n".join(lines).rstrip() + "\n"


def build_layout_json(root: Path, manifest: dict[str, Any], template_path: Path) -> str:
    try:
        document = json.loads(template_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise BuildError(f"Cannot read layout template {template_path}: {exc}") from exc

    # Preserve identity and layout metadata exactly; replace only the editorial content tree.
    new_parts: list[dict[str, Any]] = []
    for part in manifest["parts"]:
        poems: list[dict[str, Any]] = []
        for section in part["sections"]:
            content = read_section(root, section)
            poems.append({
                "id": section["id"],
                "titulo": f"{section['id']}. {section['title']}" if len(section["id"]) > 1 and "." in section["id"] else f"{section['id']}. {section['title']}",
                "texto": markdown_to_text(content),
                "texto_markdown": content,
                "archivo_fuente": section["path"],
                "estado_editorial": "borrador",
                "revision_pendiente": section.get("review_status", "pending"),
            })
        new_parts.append({"titulo": part["title"], "poemas": poems})

    document["partes"] = new_parts
    document["subtitulo"] = "Libro Blanco Nacional — edición de trabajo consolidada en seis partes y treinta secciones; contenido sujeto a validación."
    document["estado_editorial"] = "borrador_no_aprobado"
    document["fuente_estructura"] = "docs/book/sections_manifest.json"
    document["numero_secciones"] = sum(len(part["sections"]) for part in manifest["parts"])
    return json.dumps(document, ensure_ascii=False, indent=2) + "\n"


def build_outputs(root: Path, manifest_path: Path, template_path: Path) -> tuple[str, str]:
    manifest = load_manifest(manifest_path)
    markdown = build_markdown(root, manifest)
    layout_json = build_layout_json(root, manifest, template_path)
    return markdown, layout_json


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check generated files without writing")
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE)
    parser.add_argument("--markdown-output", type=Path, default=DEFAULT_MARKDOWN)
    parser.add_argument("--json-output", type=Path, default=DEFAULT_JSON)
    args = parser.parse_args(argv)

    try:
        markdown, layout_json = build_outputs(ROOT, args.manifest, args.template)
    except BuildError as exc:
        print(f"BUILD FAILED: {exc}", file=sys.stderr)
        return 1

    outputs = ((args.markdown_output, markdown), (args.json_output, layout_json))
    if args.check:
        mismatches = [str(path.relative_to(ROOT)) for path, expected in outputs
                      if not path.is_file() or path.read_text(encoding="utf-8") != expected]
        if mismatches:
            print("BUILD CHECK FAILED; regenerate these artifacts:")
            for path in mismatches:
                print(f"- {path}")
            return 1
        print("BUILD CHECK OK — manuscript and layout JSON match the 30-section manifest.")
        return 0

    for path, content in outputs:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print(f"Written: {path.relative_to(ROOT)} ({len(content)} characters)")
    print("NOTE: compilation is structural; factual, legal, financial and print reviews remain separate.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
