#!/usr/bin/env python3
"""Script de preflight para PDFs de ESPAÑA 2045.

Ejecuta qpdf, pdfinfo, pdffonts, pdftotext, pdftoppm y genera un informe de preflight.

Uso: py scripts/preflight_pdfs.py [archivo_pdf]
Si no se especifica archivo, verifica ambos PDFs (digital e imprenta).
"""

import subprocess
import sys
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POPLER_BIN = ROOT / "poppler" / "poppler-26.09.0" / "Library" / "bin"
QPDF_BIN = Path(r"C:\Program Files\qpdf\bin")

# Agregar al PATH para este proceso
os.environ["PATH"] = str(POPLER_BIN) + os.pathsep + str(QPDF_BIN) + os.pathsep + os.environ.get("PATH", "")

# Configurar stdout para manejar Unicode en Windows
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

PDF_DIGITAL = ROOT / "ESPANA_2045_LIBRO_digital.pdf"
PDF_PRINT = ROOT / "ESPANA_2045_LIBRO_imprenta.pdf"


def run_cmd(cmd, description=""):
    """Ejecuta un comando y captura salida."""
    try:
        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=60,
            encoding="utf-8", errors="replace"
        )
        return {
            "returncode": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "description": description,
        }
    except FileNotFoundError as e:
        return {
            "returncode": -1,
            "stdout": "",
            "stderr": f"Comando no encontrado: {cmd[0]} ({e})",
            "description": description,
        }
    except subprocess.TimeoutExpired as e:
        return {
            "returncode": -1,
            "stdout": "",
            "stderr": f"Timeout agotado: {cmd[0]}",
            "description": description,
        }


def check_pdf(pdf_path):
    """Ejecuta preflight completo en un PDF."""
    print(f"\n{'='*70}")
    print(f"PREFLIGHT: {pdf_path.name}")
    print(f"{'='*70}")

    if not pdf_path.exists():
        print(f"ERROR: Archivo no encontrado: {pdf_path}")
        return

    size_kb = pdf_path.stat().st_size / 1024
    print(f"Tamaño: {size_kb:.1f} KB")

    # 1. pdfinfo - metadatos y páginas
    print("\n--- pdfinfo ---")
    r = run_cmd(["pdfinfo", str(pdf_path)], "pdfinfo metadatos")
    print(r["stdout"] or "(sin salida)")
    if r["stderr"]:
        print(f"STDERR: {r['stderr']}")

    # 2. pdffonts - fuentes embebidas
    print("\n--- pdffonts ---")
    r = run_cmd(["pdffonts", str(pdf_path)], "pdffonts fuentes")
    print(r["stdout"] or "(sin salida de fuentes)")
    if r["stderr"]:
        print(f"STDERR: {r['stderr']}")

    # 3. qpdf --check - integridad estructural
    print("\n--- qpdf --check ---")
    r = run_cmd(["qpdf", "--check", str(pdf_path)], "qpdf integridad")
    print(r["stdout"] or "(sin salida)")
    if r["stderr"]:
        print(f"STDERR: {r['stderr']}")

    # 4. pdftotext - extraer texto (verificar que hay contenido)
    print("\n--- pdftotext (primeras 30 líneas) ---")
    r = run_cmd(["pdftotext", str(pdf_path), "-"], "pdftotext extracción")
    lines = r["stdout"].split("\n")[:30]
    print("\n".join(lines))
    if len(r["stdout"].split("\n")) > 30:
        print(f"... ({len(r['stdout'].split("\n")) - 30} líneas más)")
    if r["stderr"]:
        print(f"STDERR: {r['stderr']}")

    # 5. pdftoppm - renderizar primera página (verificar que se puede renderizar)
    print("\n--- pdftoppm (render página 1) ---")
    test_png = ROOT / "test_render_page1.png"
    r = run_cmd(["pdftoppm", "-f", "1", "-l", "1", "-r", "50", "-png", str(pdf_path), str(test_png)], "pdftoppm render")
    if test_png.exists():
        size = test_png.stat().st_size / 1024
        print(f"Página 1 renderizada OK: {test_png.name} ({size:.1f} KB)")
        test_png.unlink()
    else:
        print(f"ERROR renderizando página: {r['stderr']}")


def main():
    if len(sys.argv) > 1:
        for arg in sys.argv[1:]:
            check_pdf(Path(arg))
    else:
        if PDF_DIGITAL.exists():
            check_pdf(PDF_DIGITAL)
        if PDF_PRINT.exists():
            check_pdf(PDF_PRINT)

    print("\n" + "="*70)
    print("RESUMEN DE PREFLIGHT")
    print("="*70)
    print("Estado de herramientas:")
    print(f"  qpdf:           {'OK' if Path(r'C:\Program Files\qpdf\bin\qpdf.exe').exists() else 'NO INSTALADO'}")
    print(f"  pdfinfo:        {'OK' if (POPLER_BIN / 'pdfinfo.exe').exists() else 'NO INSTALADO'}")
    print(f"  pdffonts:       {'OK' if (POPLER_BIN / 'pdffonts.exe').exists() else 'NO INSTALADO'}")
    print(f"  pdftotext:      {'OK' if (POPLER_BIN / 'pdftotext.exe').exists() else 'NO INSTALADO'}")
    print(f"  pdftoppm:       {'OK' if (POPLER_BIN / 'pdftoppm.exe').exists() else 'NO INSTALADO'}")
    print()
    print("Nota: Para preflight de imprenta completo, todas las fuentes deben estar")
    print("embebidas (emb = yes en pdffonts) y qpdf --check no debe reportar daños.")
    print("Los PDFs generados por reportlab incluyen fuentes base 14 (Helvetica,")
    print("Times-Roman, Symbol) que pueden no estar embebidas dependiendo de la")
    print("configuración. Para imprenta definitiva, usar Ghostscript para embebir")
    print("todas las fuentes o verificar con una herramienta de preflight profesional.")


if __name__ == "__main__":
    main()
