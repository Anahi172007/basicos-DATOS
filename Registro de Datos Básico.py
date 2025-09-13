import tkinter as tk
from tkinter import messagebox

# Función para agregar texto a la lista
def agregar_dato():
    dato = entrada.get()
    if dato:
        lista.insert(tk.END, dato)
        entrada.delete(0, tk.END)
    else:
        messagebox.showwarning("Campo vacío", "Por favor ingresa un dato antes de agregar.")

# Función para limpiar la lista
def limpiar_lista():
    lista.delete(0, tk.END)

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Aplicación de Registro de Datos")

# Etiqueta de instrucción
etiqueta = tk.Label(ventana, text="Ingrese un dato:")
etiqueta.grid(row=0, column=0, padx=10, pady=10)

# Campo de texto
entrada = tk.Entry(ventana, width=40)
entrada.grid(row=0, column=1, padx=10, pady=10)

# Botón "Agregar"
boton_agregar = tk.Button(ventana, text="Agregar", command=agregar_dato)
boton_agregar.grid(row=0, column=2, padx=10, pady=10)

# Lista para mostrar los datos
lista = tk.Listbox(ventana, width=60, height=10)
lista.grid(row=1, column=0, columnspan=3, padx=10, pady=10)

# Botón "Limpiar"
boton_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar_lista)
boton_limpiar.grid(row=2, column=1, pady=10)

# Ejecutar la aplicación
ventana.mainloop()