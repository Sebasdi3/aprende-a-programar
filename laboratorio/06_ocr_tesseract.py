"""Lecciones 50 y 52: leer una imagen con Tesseract, antes y después de preprocesar.

Necesitas el programa Tesseract instalado (con el idioma español, "spa"):
  Windows: https://github.com/UB-Mannheim/tesseract/wiki
  Linux:   sudo apt install tesseract-ocr tesseract-ocr-spa
Si en Windows no lo encuentra, descomenta la línea de tesseract_cmd.

Ejecuta:  python 06_ocr_tesseract.py [imagen.png]
Sin argumentos crea una imagen de prueba, algo torcida y con ruido.
"""
import sys

import cv2
import numpy as np
import pytesseract
from PIL import Image, ImageDraw, ImageFont

# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def imagen_de_prueba():
    im = Image.new("L", (520, 110), 255)
    ImageDraw.Draw(im).text((20, 25), "Cedula V-12345678", font=ImageFont.load_default(size=44), fill=60)
    im = im.rotate(2, fillcolor=255)
    ruido = np.random.default_rng(0).integers(0, 60, (110, 520), dtype=np.uint8)
    return Image.fromarray(np.clip(np.array(im, dtype=int) - ruido, 0, 255).astype(np.uint8))


def preprocesar(img):
    gris = np.array(img.convert("L"))
    _, bn = cv2.threshold(gris, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return Image.fromarray(bn)


img = Image.open(sys.argv[1]) if len(sys.argv) > 1 else imagen_de_prueba()
config = "--psm 6"
print("Original      :", pytesseract.image_to_string(img, config=config).strip())
print("Preprocesada  :", pytesseract.image_to_string(preprocesar(img), config=config).strip())

datos = pytesseract.image_to_data(preprocesar(img), config=config, output_type=pytesseract.Output.DICT)
for palabra, conf in zip(datos["text"], datos["conf"]):
    if palabra.strip():
        print(f"  {palabra!r:20} confianza {conf}")
