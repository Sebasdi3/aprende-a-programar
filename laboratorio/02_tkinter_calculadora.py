"""Lección 35: calculadora con interfaz. Lógica separada de la ventana.

Ejecuta:  python 02_tkinter_calculadora.py
"""
import tkinter as tk

OPERACIONES = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
}


def calcular(a, op, b):
    try:
        return OPERACIONES[op](float(a), float(b))
    except (KeyError, ValueError, ZeroDivisionError):
        return "Error"


def main():
    v = tk.Tk()
    v.title("Calculadora")
    a = tk.Entry(v, width=10)
    b = tk.Entry(v, width=10)
    op = tk.StringVar(value="+")
    resultado = tk.Label(v, text="", font=("Courier", 16))

    a.grid(row=0, column=0, padx=6, pady=8)
    tk.OptionMenu(v, op, *OPERACIONES).grid(row=0, column=1)
    b.grid(row=0, column=2, padx=6)
    tk.Button(
        v, text="=", command=lambda: resultado.config(text=calcular(a.get(), op.get(), b.get()))
    ).grid(row=0, column=3, padx=6)
    resultado.grid(row=1, column=0, columnspan=4, pady=8)
    v.mainloop()


if __name__ == "__main__":
    main()
