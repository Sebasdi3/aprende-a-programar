#!/usr/bin/env python3
"""Descarga a assets/pyodide/ los paquetes de Pyodide indicados (y sus dependencias).

Uso: descargar_paquetes_pyodide.py VERSION DESTINO paquete [paquete ...]
"""
import hashlib, json, os, sys, urllib.request

version, dest, *pedidos = sys.argv[1:]
bases = [
    f"https://cdn.jsdelivr.net/pyodide/v{version}/full/",
    f"https://github.com/pyodide/pyodide/releases/download/{version}/",
]
lock = json.load(open(os.path.join(dest, "pyodide-lock.json"), encoding="utf-8"))["packages"]

hechos, cola = set(), list(pedidos)
while cola:
    n = cola.pop()
    if n in hechos:
        continue
    hechos.add(n)
    p = lock[n]
    cola += p.get("depends", [])
    ruta = os.path.join(dest, p["file_name"])
    if os.path.exists(ruta) and hashlib.sha256(open(ruta, "rb").read()).hexdigest() == p["sha256"]:
        print("ya está", p["file_name"])
        continue
    for base in bases:
        try:
            datos = urllib.request.urlopen(base + p["file_name"], timeout=120).read()
        except Exception as e:  # prueba la siguiente dirección
            print("no se pudo", base + p["file_name"], e)
            continue
        if hashlib.sha256(datos).hexdigest() != p["sha256"]:
            print("sha256 distinto en", base)
            continue
        open(ruta, "wb").write(datos)
        print("descargado", p["file_name"], len(datos) // 1024, "KB")
        break
    else:
        sys.exit(f"No se pudo descargar {p['file_name']}")
