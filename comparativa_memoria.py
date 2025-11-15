import tkinter as tk
from tkinter import messagebox

# generacion de la lista (para el ejemplo)
lista_estudiantes_en_ram = []

def agregar_estudiante():
    """Función para tomar el dato del campo y agregarlo a la lista."""
    nombre = campo_nombre.get()
    if nombre != "":
        lista_estudiantes_en_ram.append(nombre) #insert en la bd
        actualizar_lista_visual()   #en tkinter
        campo_nombre.delete(0, tk.END)  # limpieza de la entrada (interface)
    else:
        messagebox.showwarning("Error", "¡Debes escribir un nombre!")

def actualizar_lista_visual():
    """Actualiza el cuadro de texto con los nombres actuales de la lista."""
    texto_lista.config(state=tk.NORMAL)  # Habilitar edición temporalmente
    texto_lista.delete(1.0, tk.END)     # Borrar contenido anterior
    
    if lista_estudiantes_en_ram:
        contenido = "\n".join([f"{n}" for n in lista_estudiantes_en_ram])
        texto_lista.insert(tk.END, contenido)
    else:
        texto_lista.insert(tk.END, "LISTA VACÍA. Los datos no persisten.")

    texto_lista.config(state=tk.DISABLED) # Deshabilitar edición (solo lectura)


# Configuración de la Interfaz Gráfica (Tkinter)


root = tk.Tk()
root.title("Programa sin BASE DE DATOS")
root.geometry("500x700")
#root.resizable(False, False)

# Título
tk.Label(root, text="PROGRAMA EN MEMORIA", font=("Arial", 14, "bold"), fg="darkblue").pack(pady=10)

# Entrada de Nombre
tk.Label(root, text="Nombre del Estudiante:", font=("Arial", 13)).pack()
campo_nombre = tk.Entry(root, width=30, bd=2)
campo_nombre.pack(pady=5)

# Botón Agregar
boton_agregar = tk.Button(root, text="➕ Agregar a la Lista (Memoria)", command=agregar_estudiante, bg="lightgreen", fg="black")
boton_agregar.pack(pady=5)

# Separador
tk.Label(root, text="--- Contenido de la Lista ---", font=("Arial", 10, "italic")).pack(pady=5)

# Área de visualización de la lista
texto_lista = tk.Text(root, height=8, width=40, state=tk.DISABLED, bg="lightgray")
texto_lista.pack(pady=10)

# Inicializar la visualización
actualizar_lista_visual()

# Mensaje de advertencia
tk.Label(root, text="Los datos aquí solo duran mientras la ventana esté abierta.", fg="red", font=("Arial", 14)).pack()

# Iniciar el bucle de la interfaz
root.mainloop()

# 2. PUNTO CLAVE: El programa termina, ¡la lista se pierde!
# print("El programa ha terminado y la lista en RAM ha desaparecido.")