"""Lección 32 (Tkinter): una ventana con una caja de texto, un botón y una etiqueta.

Ejecuta:  python 01_tkinter_saludo.py
"""
import tkinter as tk


def saludar(nombre):
    """La lógica va aparte de la ventana, así se puede probar sola."""
    if not nombre.strip():
        return "Escribe tu nombre"
    return f"Hola, {nombre.strip()}"


def main():
    ventana = tk.Tk()
    ventana.title("Saludo")
    ventana.geometry("280x160")

    caja = tk.Entry(ventana)
    caja.pack(pady=10)
    etiqueta = tk.Label(ventana, text="")

    def al_pulsar():
        etiqueta.config(text=saludar(caja.get()))

    tk.Button(ventana, text="Saludar", command=al_pulsar).pack()
    etiqueta.pack(pady=10)
    ventana.mainloop()


if __name__ == "__main__":
    main()
