import tkinter as tk
import subprocess

#Funciones para abrir los proyectos#
def abrir_algoritmos():
    subprocess.Popen(["python", "proyecto_algoritmos.py"])

def abrir_algebra():
    subprocess.Popen(["python", "proyecto_algebra.py"])

def abrir_matematica():
    subprocess.Popen(["python", "proyecto_matematica.py"])

#Ventana principal#
root = tk.Tk()
root.title("Panel de Control - Proyectos II Ciclo Sección B")
root.geometry("600x450")
root.config(bg="#e9ecef")

#Título#
titulo = tk.Label(
    root,
    text="Proyectos II Ciclo - Sección B",
    font=("Arial", 20, "bold"),
    bg="#e9ecef",
    fg="#333"
)
titulo.pack(pady=30)

#Botones#
btn_algoritmos = tk.Button(
    root,
    text="Algoritmos",
    font=("Arial", 14),
    bg="#0078D7",
    fg="white",
    width=25,
    height=2,
    command=abrir_algoritmos
)
btn_algoritmos.pack(pady=10)

btn_algebra = tk.Button(
    root,
    text="Álgebra Lineal",
    font=("Arial", 14),
    bg="#28a745",
    fg="white",
    width=25,
    height=2,
    command=abrir_algebra
)
btn_algebra.pack(pady=10)

btn_matematica = tk.Button(
    root,
    text="Matemática Discreta",
    font=("Arial", 14),
    bg="#ffc107",
    fg="black",
    width=25,
    height=2,
    command=abrir_matematica
)
btn_matematica.pack(pady=10)

#Ejecutar ventana#
root.mainloop()
