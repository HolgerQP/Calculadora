import tkinter as tk

# ---------------- FUNCIONES ----------------
def click(valor):
    pantalla.insert(tk.END, valor)

def limpiar():
    pantalla.delete(0, tk.END)

def calcular():
    try:
        resultado = eval(pantalla.get())
        pantalla.delete(0, tk.END)
        pantalla.insert(tk.END, str(resultado))
    except:
        pantalla.delete(0, tk.END)
        pantalla.insert(tk.END, "Error")

# ---------------- VENTANA ----------------
ventana = tk.Tk()
ventana.title("Calculadora Pro")
ventana.geometry("420x600")
ventana.resizable(False, False)
ventana.configure(bg="#0f0f0f")  # fondo negro

# ---------------- PANTALLA ----------------
pantalla = tk.Entry(
    ventana,
    font=("Arial", 28),
    bg="#1e1e1e",
    fg="white",
    borderwidth=0,
    justify="right"
)
pantalla.pack(fill="both", ipadx=10, ipady=25, padx=15, pady=20)

# ---------------- BOTONES ----------------
frame = tk.Frame(ventana, bg="#0f0f0f")
frame.pack()

botones = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "=", "+"
]

def crear_boton(texto):
    if texto == "=":
        return tk.Button(
            frame,
            text=texto,
            font=("Arial", 18),
            bg="#00c853",
            fg="white",
            width=5,
            height=2,
            command=calcular
        )
    else:
        return tk.Button(
            frame,
            text=texto,
            font=("Arial", 18),
            bg="#2c2c2c",
            fg="white",
            activebackground="#444",
            activeforeground="white",
            width=5,
            height=2,
            command=lambda x=texto: click(x)
        )

fila = 0
columna = 0

for b in botones:
    btn = crear_boton(b)
    btn.grid(row=fila, column=columna, padx=8, pady=8)
    columna += 1
    if columna > 3:
        columna = 0
        fila += 1

# ---------------- BOTÓN LIMPIAR ----------------
tk.Button(
    ventana,
    text="C",
    font=("Arial", 18),
    bg="#d32f2f",
    fg="white",
    width=18,
    height=2,
    command=limpiar
).pack(pady=15)

ventana.mainloop()