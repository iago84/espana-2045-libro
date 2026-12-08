from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_book


class BuildBookTests(unittest.TestCase):
    def test_legacy_sources_are_archived_and_referenced(self) -> None:
        self.assertTrue((ROOT / 'docs/archive/legacy/CATALOGO_PANTAS_GENERADORAS.md').is_file())
        self.assertTrue((ROOT / 'docs/archive/legacy/PROMPT_GPT_PLANTAS_GENERADORAS.md').is_file())
        validator = (ROOT / 'scripts/validate_book.py').read_text(encoding='utf-8')
        self.assertIn('docs/archive/legacy/CATALOGO_PANTAS_GENERADORAS.md', validator)
        self.assertIn('docs/archive/legacy/PROMPT_GPT_PLANTAS_GENERADORAS.md', validator)

    def test_manifest_has_six_parts_and_thirty_unique_sections(self) -> None:
        manifest = build_book.load_manifest(ROOT / "docs/book/sections_manifest.json")
        self.assertEqual(len(manifest["parts"]), 6)
        sections = [section for part in manifest["parts"] for section in part["sections"]]
        self.assertEqual(len(sections), 30)
        self.assertEqual(len({section["id"] for section in sections}), 30)

    def test_all_manifest_sources_exist_and_have_content(self) -> None:
        manifest = build_book.load_manifest(ROOT / "docs/book/sections_manifest.json")
        for part in manifest["parts"]:
            for section in part["sections"]:
                content = build_book.read_section(ROOT, section)
                self.assertGreater(len(content), 80, section["path"])

    def test_section_body_removes_legacy_title_and_nests_subheadings(self) -> None:
        sample = "\n".join(["# Legacy title", "", "### Subheading", "", "#### Detail"])
        body = build_book.section_body(sample)
        self.assertNotIn("# Legacy title", body)
        self.assertIn("#### Subheading", body)
        self.assertIn("##### Detail", body)
        self.assertNotIn("### Subheading", body.splitlines())

    def test_markdown_to_text_keeps_links_tables_and_math_content(self) -> None:
        sample = "# Heading\n\n**Bold** [source](https://example.org)\n\n| A | B |\n|---|---|\n| 1 | 2 |"
        text = build_book.markdown_to_text(sample)
        self.assertIn("Heading", text)
        self.assertIn("Bold", text)
        self.assertIn("https://example.org", text)
        self.assertIn("1", text)
        self.assertIn("2", text)

    def test_generated_json_preserves_author_publisher_and_isbn(self) -> None:
        _, generated = build_book.build_outputs(
            ROOT,
            ROOT / "docs/book/sections_manifest.json",
            ROOT / "ESPANA_2045_spec_maquetacion.json",
        )
        parsed = json.loads(generated)
        self.assertEqual(parsed["autora"], "Yago Suyoka")
        self.assertEqual(parsed["editorial"], "NAIRA STUDIO LTD")
        self.assertEqual(parsed["isbn"], "<PLACEHOLDER>")
        self.assertEqual(sum(len(part["poemas"]) for part in parsed["partes"]), 30)
        self.assertTrue(all("texto_markdown" in section for part in parsed["partes"] for section in part["poemas"]))


if __name__ == "__main__":
    unittest.main()
