"""Escribe assets/pglite/tienda.sql: la base «tienda» del curso (la misma que usan los
verificadores) para que la app la cargue en PGlite. No necesita servidores.
Uso:  python3 tools/sql_curso/exportar_base.py"""
import os, sys
sys.argv = ["x"]
from comun import BASE

destino = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "pglite", "tienda.sql")
os.makedirs(os.path.dirname(destino), exist_ok=True)
with open(destino, "w", encoding="utf-8") as f:
    f.write("-- Base «tienda» del curso de SQL. Generada por tools/sql_curso/exportar_base.py (no editar a mano).\n")
    f.write(BASE.strip() + "\n")
print("ok", os.path.normpath(destino))
