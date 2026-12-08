#!/usr/bin/env bash
# Structural and representative-render preflight for the inherited print PDFs.
set -euo pipefail

OUT_DIR="${1:-artifacts/pdf-preflight}"
mkdir -p "$OUT_DIR/renders"
REPORT="$OUT_DIR/PREFLIGHT_REPORT.txt"
: > "$REPORT"

for command in qpdf pdfinfo pdffonts pdfimages pdftotext pdftoppm file; do
  command -v "$command" >/dev/null 2>&1 || {
    echo "Missing required PDF tool: $command" >&2
    exit 2
  }
done

PDFS=(
  "ESPANA_2045_LIBRO_imprenta.pdf"
  "ESPANA_2045_cubierta.pdf"
)

FAILED=0
for pdf in "${PDFS[@]}"; do
  if [[ ! -s "$pdf" ]]; then
    echo "FAIL: missing or empty PDF: $pdf" | tee -a "$REPORT"
    FAILED=1
    continue
  fi

  stem="${pdf%.pdf}"
  {
    echo
    echo "================================================================"
    echo "FILE: $pdf"
    echo "SIZE: $(stat -c '%s bytes' "$pdf")"
    file "$pdf"
    echo
    echo "-- qpdf --check --"
  } >> "$REPORT"

  if qpdf --check "$pdf" >> "$REPORT" 2>&1; then
    echo "QPDF: PASS" >> "$REPORT"
  else
    echo "QPDF: FAIL" >> "$REPORT"
    FAILED=1
  fi

  pdfinfo -box "$pdf" >> "$REPORT" 2>&1 || {
    echo "PDFINFO: FAIL" >> "$REPORT"
    FAILED=1
    continue
  }

  pages="$(pdfinfo "$pdf" | awk '/^Pages:/ {print $2; exit}')"
  if [[ -z "$pages" || "$pages" -lt 1 ]]; then
    echo "FAIL: invalid page count for $pdf" | tee -a "$REPORT"
    FAILED=1
    continue
  fi
  echo "PAGE_COUNT: $pages" >> "$REPORT"

  {
    echo
    echo "-- Fonts (pdffonts) --"
    pdffonts "$pdf" || true
    echo
    echo "-- Embedded images (pdfimages -list) --"
    pdfimages -list "$pdf" || true
  } >> "$REPORT" 2>&1

  text_file="$OUT_DIR/${stem}.txt"
  if pdftotext -layout "$pdf" "$text_file" 2>> "$REPORT" && [[ -s "$text_file" ]]; then
    echo "TEXT_EXTRACTION: PASS ($(wc -c < "$text_file") bytes)" >> "$REPORT"
  else
    echo "TEXT_EXTRACTION: WARN (empty or unavailable text layer)" >> "$REPORT"
  fi

  middle=$(( (pages + 1) / 2 ))
  declare -A seen=()
  for page in 1 "$middle" "$pages"; do
    [[ -n "${seen[$page]:-}" ]] && continue
    seen[$page]=1
    prefix="$OUT_DIR/renders/${stem}-page-${page}"
    if pdftoppm -f "$page" -l "$page" -singlefile -png -r 150 "$pdf" "$prefix" >/dev/null 2>> "$REPORT"; then
      echo "RENDER: PASS page $page -> ${prefix}.png" >> "$REPORT"
    else
      echo "RENDER: FAIL page $page" >> "$REPORT"
      FAILED=1
    fi
  done
  unset seen

done

echo >> "$REPORT"
if [[ "$FAILED" -eq 0 ]]; then
  echo "OVERALL: STRUCTURAL PREFLIGHT PASS" | tee -a "$REPORT"
else
  echo "OVERALL: PREFLIGHT FAILURE — inspect report and renders" | tee -a "$REPORT"
fi

exit "$FAILED"
