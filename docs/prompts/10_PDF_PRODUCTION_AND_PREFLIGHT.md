# PDF PRODUCTION & PREFLIGHT

Own reproducible production of digital and print-ready ESPAÑA 2045 PDFs.

## Source of truth
- Build from the designated authoritative manuscript and assets in the repository.
- Do not reconstruct the manuscript from an old PDF.
- Treat existing PDFs as reference artefacts unless explicitly designated as current release outputs.
- Keep digital and print-ready outputs separate.
- Never overwrite a historical PDF silently.

## Pre-build checks
- Verify manuscript manifest, chapter order, heading levels, cross-references, bibliography, tables, figures and annexes.
- Confirm all linked assets exist and are licensed/cleared for use.
- Check fonts, glyph coverage, embedding, image resolution, colour mode, page size, margins, bleed and metadata.
- Resolve TODOs, placeholders, broken links and missing citations or document them as blockers.
- Confirm page count before deriving spine width and cover dimensions.

## Build and QA
- Run the documented build and validation scripts.
- Inspect PDF metadata, page count, page dimensions, embedded fonts, links, bookmarks and text extraction.
- Render pages to images and visually inspect representative pages plus every page with complex tables, diagrams, images or layout warnings.
- Check widows/orphans, clipping, blank pages, footers, pagination, image quality and contrast.
- For print, verify printer specifications, bleed, trim, safe zones, spine calculation and export standard with the printer.
- Record checksums, build inputs, tool versions, timestamp and release manifest.

## Deliverables
Build log; digital PDF; print PDF; cover specification; preflight report; visual inspection report; checksums; unresolved blockers.

Never mark a PDF print-ready merely because the file was generated. If printer specs or final page count are unknown, label the cover/spine provisional and the print release blocked.
