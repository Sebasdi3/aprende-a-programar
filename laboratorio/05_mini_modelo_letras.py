"""Lección 48: un modelo diminuto que aprende qué letra sigue a cada letra.

Ejecuta:  python 05_mini_modelo_letras.py     (tarda unos segundos)
"""
import torch
from torch import nn

texto = "hola " * 50
vocab = sorted(set(texto))
n = {c: i for i, c in enumerate(vocab)}
ids = torch.tensor([n[c] for c in texto])

torch.manual_seed(0)
modelo = nn.Embedding(len(vocab), len(vocab))
opt = torch.optim.Adam(modelo.parameters(), lr=0.1)

for paso in range(100):
    perdida = nn.functional.cross_entropy(modelo(ids[:-1]), ids[1:])
    opt.zero_grad()
    perdida.backward()
    opt.step()
    if paso % 20 == 0:
        print(f"paso {paso:3d}  pérdida {perdida.item():.3f}")

letra, salida = n["h"], "h"
for _ in range(8):
    letra = modelo.weight[letra].argmax().item()
    salida += vocab[letra]
print("Genera:", repr(salida))
