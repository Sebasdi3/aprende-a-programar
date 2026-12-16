"""Lecciones 43 a 45: la misma neurona entrenada a mano (NumPy) y con PyTorch.

Los dos aprenden w para que w * x se acerque a y = 2 * x. Deben dar ~2.0.

Ejecuta:  python 04_red_numpy_vs_torch.py
"""
import numpy as np
import torch

x = np.array([1.0, 2.0, 3.0])
y = 2 * x

# --- NumPy: tú calculas el gradiente ---
w = 0.0
for paso in range(50):
    grad = np.mean(2 * (w * x - y) * x)
    w -= 0.05 * grad
print("NumPy  :", round(w, 3))

# --- PyTorch: él calcula el gradiente ---
xt = torch.tensor(x, dtype=torch.float32)
yt = 2 * xt
wt = torch.tensor(0.0, requires_grad=True)
opt = torch.optim.SGD([wt], lr=0.05)
for paso in range(50):
    perdida = ((wt * xt - yt) ** 2).mean()
    opt.zero_grad()
    perdida.backward()
    opt.step()
print("PyTorch:", round(wt.item(), 3))
