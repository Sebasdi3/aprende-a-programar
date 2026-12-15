"""Lección 54: extraer texto de un PDF y de un Word sin usar OCR.

Ejecuta:  python 07_pdf_y_word.py [archivo.pdf|archivo.docx]
Sin argumentos crea un PDF y un Word de prueba.
"""
import sys
from pathlib import Path

import docx
import pymupdf


def texto_de(ruta):
    ruta = Path(ruta)
    ext = ruta.suffix.lower()
    if ext == ".pdf":
        with pymupdf.open(ruta) as pdf:
            paginas = [p.get_text().strip() for p in pdf]
        vacias = [n for n, t in enumerate(paginas, 1) if not t]
        if vacias:
            print(f"  páginas sin texto (probable escaneo, necesitan OCR): {vacias}")
        return "\n".join(paginas)
    if ext == ".docx":
        return "\n".join(p.text for p in docx.Document(ruta).paragraphs)
    return ruta.read_text(encoding="utf-8")


if len(sys.argv) > 1:
    archivos = [Path(a) for a in sys.argv[1:]]
else:
    pdf = pymupdf.open()
    pdf.new_page().insert_text((72, 72), "Hola desde un PDF")
    pdf.new_page()  # página vacía
    pdf.save("prueba.pdf")
    d = docx.Document()
    d.add_paragraph("Hola desde un Word")
    d.save("prueba.docx")
    archivos = [Path("prueba.pdf"), Path("prueba.docx")]

for a in archivos:
    print(a, "->", repr(texto_de(a)))
