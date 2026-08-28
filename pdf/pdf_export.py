# -*- coding: utf-8 -*-
"""
pdf_export.py — HTML -> PDF con Playwright Chromium, 1 slide = 1 página exacta.
Patrón probado: CSS @page 1920x1080 + prefer_css_page_size.
Uso: python pdf_export.py <input.html> <output.pdf>
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

def export(html_path: str, pdf_path: str):
    html_path = Path(html_path).resolve()
    pdf_path = Path(pdf_path).resolve()
    assert html_path.exists(), f"No existe {html_path}"
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--force-color-profile=srgb", "--font-render-hinting=none"])
        page = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=2)
        page.goto(f"file:///{html_path.as_posix()}")
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(1200)  # fuentes + animaciones
        n = page.evaluate("document.querySelectorAll('.slide').length")
        page.emulate_media(media="print")
        page.pdf(
            path=str(pdf_path),
            width="1920px", height="1080px",
            print_background=True,
            prefer_css_page_size=True,
            margin={"top": "0", "bottom": "0", "left": "0", "right": "0"},
        )
        browser.close()
    # verificar páginas (pypdf global)
    try:
        from pypdf import PdfReader
        reader = PdfReader(str(pdf_path))
        n_pages = len(reader.pages)
        print(f"OK {pdf_path} slides_html={n} paginas_pdf={n_pages} bytes={pdf_path.stat().st_size}")
        assert n_pages == n, f"MISMATCH: {n_pages} paginas vs {n} slides"
    except ImportError:
        print(f"OK {pdf_path} slides_html={n} bytes={pdf_path.stat().st_size} (fitz no disponible, verificar paginas aparte)")

if __name__ == "__main__":
    export(sys.argv[1], sys.argv[2])
