# Laboratorio de escritorio

La app del celular solo puede ejecutar Python puro (más NumPy y Pillow). Aquí están los ejemplos
**reales** de lo que las lecciones explican con librerías que no corren en el teléfono.

## Instalar

1. Python 3.10 o más nuevo (en Windows, marca "Add Python to PATH"). Tkinter viene con el instalador de Windows.
2. En esta carpeta:
   ```
   python -m venv .venv
   .venv\Scripts\activate        (Linux/Mac: source .venv/bin/activate)
   pip install -r requirements.txt
   ```
3. Para el OCR, instala el programa Tesseract (ver `06_ocr_tesseract.py`).

## Ejemplos

`python lab.py` abre un menú, o ejecuta cada archivo directamente.

| Archivo | Lección | Qué muestra |
|---|---|---|
| `01_tkinter_saludo.py` | 32 | Ventana con caja de texto y botón |
| `02_tkinter_calculadora.py` | 35 | Calculadora con lógica separada de la ventana |
| `03_numpy_basico.py` | 40 | Arreglos, `shape`, `*` frente a `@` |
| `04_red_numpy_vs_torch.py` | 43 a 45 | La misma neurona con NumPy y con PyTorch |
| `05_mini_modelo_letras.py` | 48 | Entrenar y generar texto con PyTorch |
| `06_ocr_tesseract.py` | 50, 52 | OCR antes y después de preprocesar |
| `07_pdf_y_word.py` | 54 | Texto de PDF y Word; detectar páginas escaneadas |
| `08_crnn_ctc.py` | 63 | CRNN con CTC entrenada con dígitos dibujados |

## Estado de la verificación

Los ejemplos 03 a 08 se ejecutaron en Linux (Python 3.13, NumPy, PyTorch CPU, Tesseract) con el resultado esperado.
**Los ejemplos 01 y 02 (Tkinter) no se pudieron ejecutar** donde se escribieron, solo se comprobó su sintaxis: si algo falla, avisa.
PaddleOCR (lección 51) no está aquí: instálalo siguiendo su documentación, que cambia entre versiones.
