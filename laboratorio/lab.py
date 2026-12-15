"""Menú del laboratorio: lista los ejemplos y ejecuta el que elijas.

Ejecuta:  python lab.py
"""
import re
import subprocess
import sys
from pathlib import Path

aqui = Path(__file__).parent
ejemplos = sorted(aqui.glob("[0-9][0-9]_*.py"))
while True:
    for i, e in enumerate(ejemplos, 1):
        doc = re.search(r'"""(.*?)\n', e.read_text(encoding="utf-8")).group(1)
        print(f"{i}. {e.name:30} {doc}")
    n = input("Número (o Enter para salir): ").strip()
    if not n:
        break
    if n.isdigit() and 1 <= int(n) <= len(ejemplos):
        subprocess.run([sys.executable, str(ejemplos[int(n) - 1])], cwd=aqui)
    print()
