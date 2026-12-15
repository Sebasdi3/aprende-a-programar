"""Lección 63: una CRNN diminuta con pérdida CTC, entrenada con texto dibujado.

Aprende a leer cadenas de 3 dígitos dibujadas con la fuente por defecto de Pillow.
Es un ejemplo de juguete: muestra las piezas (convolución -> LSTM -> CTC), no un OCR real.

Ejecuta:  python 08_crnn_ctc.py      (~1 minuto en CPU)
"""
import random

import numpy as np
import torch
from PIL import Image, ImageDraw, ImageFont
from torch import nn

ALFABETO = "-0123456789"  # el índice 0 ("-") es el blanco de CTC
ALTO, ANCHO = 24, 72
FUENTE = ImageFont.load_default(size=18)


def muestra():
    texto = "".join(random.choice("0123456789") for _ in range(3))
    im = Image.new("L", (ANCHO, ALTO), 255)
    ImageDraw.Draw(im).text((random.randint(2, 12), random.randint(0, 3)), texto, font=FUENTE, fill=0)
    x = 1 - np.array(im, dtype=np.float32) / 255
    return torch.tensor(x)[None], texto


class CRNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.conv = nn.Sequential(
            nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d((2, 1)),
            nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d((2, 1)),
        )
        self.lstm = nn.LSTM(32 * (ALTO // 4), 64, batch_first=True, bidirectional=True)
        self.salida = nn.Linear(128, len(ALFABETO))

    def forward(self, x):
        f = self.conv(x)                      # (lote, canales, alto, ancho)
        b, c, h, w = f.shape
        f = f.permute(0, 3, 1, 2).reshape(b, w, c * h)  # una "columna" por paso
        f, _ = self.lstm(f)
        return self.salida(f).log_softmax(2)  # (lote, ancho, clases)


def decodificar(indices):
    r, previo = "", 0
    for i in indices:
        if i != previo and i != 0:
            r += ALFABETO[i]
        previo = i
    return r


random.seed(0)
torch.manual_seed(0)
modelo = CRNN()
opt = torch.optim.Adam(modelo.parameters(), lr=2e-3)
ctc = nn.CTCLoss(blank=0)

for paso in range(1, 1201):
    lote = [muestra() for _ in range(32)]
    x = torch.stack([m[0] for m in lote])
    objetivo = torch.tensor([ALFABETO.index(c) for _, t in lote for c in t])
    sal = modelo(x)
    perdida = ctc(sal.permute(1, 0, 2), objetivo,
                  torch.full((32,), sal.shape[1], dtype=torch.long),
                  torch.full((32,), 3, dtype=torch.long))
    opt.zero_grad()
    perdida.backward()
    opt.step()
    if paso % 100 == 0:
        print(f"paso {paso:3d}  pérdida {perdida.item():.3f}")

aciertos = 0
with torch.no_grad():
    for _ in range(200):
        x, t = muestra()
        pred = decodificar(modelo(x[None])[0].argmax(1).tolist())
        aciertos += pred == t
print(f"Exactitud en 200 muestras nuevas: {aciertos / 2:.1f}%")
