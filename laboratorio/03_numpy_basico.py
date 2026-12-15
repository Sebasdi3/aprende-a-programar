"""Lección 40 (NumPy): lo mismo que haces con ciclos, sin ciclos.

Ejecuta:  python 03_numpy_basico.py
"""
import numpy as np

a = np.array([1, 2, 3])
print("a * 2          =", a * 2)
print("suma, promedio =", a.sum(), a.mean())

m = np.array([[1, 2], [3, 4]])
print("forma          =", m.shape)
print("m * m          =\n", m * m, "  (elemento por elemento)")
print("m @ m          =\n", m @ m, "  (producto de matrices)")

# La misma cuenta que escribiste en Python puro en la lección 40:
x, y = [1, 2, 3], [4, 5, 6]
print("punto (puro)   =", sum(p * q for p, q in zip(x, y)))
print("punto (NumPy)  =", np.dot(x, y))
