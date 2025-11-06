import tkinter as tk
from tkinter import messagebox, simpledialog
import random
import pygame

# Inicializar pygame para el sonido
pygame.mixer.init()
pygame.mixer.music.load("fondo.mp3")  # Cambia por la ruta de tu archivo
pygame.mixer.music.play(-1)  # Repetir indefinidamente

sonido_disparo = pygame.mixer.Sound("disparo.wav")  # Cambia por tu sonido de disparo

# ---------------- Clase Barco ---------------- #
class Barco:
    def __init__(self, nombre, x, y, velocidad, rumbo, municiones):
        self.nombre = nombre
        self.x = x
        self.y = y
        self.velocidad = velocidad
        self.rumbo = rumbo  # "N", "S", "E", "O"
        self.municiones = municiones

    def mover(self):
        if self.rumbo == "N":
            self.y -= self.velocidad
        elif self.rumbo == "S":
            self.y += self.velocidad
        elif self.rumbo == "E":
            self.x += self.velocidad
        elif self.rumbo == "O":
            self.x -= self.velocidad

    def disparar(self):
        if self.municiones > 0:
            self.municiones -= 1
            sonido_disparo.play()
            return True
        else:
            return False

    def __str__(self):
        return f"{self.nombre} - Vel: {self.velocidad}, Rumbo: {self.rumbo}, Mun: {self.municiones}"

# ---------------- Interfaz Tkinter ---------------- #
class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Barcos 🚢")
        self.root.geometry("900x600")
        self.root.configure(bg="#d0eaff")

        self.barcos = []
        self.barco_activo = None

        # Canvas para mostrar el mar y los barcos
        self.canvas = tk.Canvas(root, width=700, height=500, bg="#66b3ff")
        self.canvas.pack(pady=20)

        # Frame lateral
        frame = tk.Frame(root, bg="#d0eaff")
        frame.pack()

        self.selector = tk.StringVar()
        self.menu = tk.OptionMenu(frame, self.selector, ())
        self.menu.pack(side=tk.LEFT, padx=10)

        tk.Button(frame, text="Nuevo Barco", command=self.crear_barco, bg="#4caf50", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(frame, text="Mover", command=self.mover_barco, bg="#2196f3", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(frame, text="Disparar", command=self.disparar_barco, bg="#f44336", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(frame, text="Cambiar Rumbo", command=self.cambiar_rumbo, bg="#ff9800", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(frame, text="Aumentar Velocidad", command=self.aumentar_velocidad, bg="#9c27b0", fg="white").pack(side=tk.LEFT, padx=5)

        self.actualizar_pantalla()

    def crear_barco(self):
        nombre = simpledialog.askstring("Nuevo Barco", "Nombre del barco:")
        if not nombre:
            return
        x = random.randint(50, 650)
        y = random.randint(50, 450)
        velocidad = random.randint(5, 15)
        rumbo = random.choice(["N", "S", "E", "O"])
        municiones = random.randint(3, 10)
        barco = Barco(nombre, x, y, velocidad, rumbo, municiones)
        self.barcos.append(barco)
        self.selector.set(nombre)
        self.actualizar_menu()

    def actualizar_menu(self):
        menu = self.menu["menu"]
        menu.delete(0, "end")
        for barco in self.barcos:
            menu.add_command(label=barco.nombre, command=lambda b=barco: self.selector.set(b.nombre))

    def mover_barco(self):
        nombre = self.selector.get()
        for barco in self.barcos:
            if barco.nombre == nombre:
                barco.mover()
        self.actualizar_pantalla()

    def disparar_barco(self):
        nombre = self.selector.get()
        for barco in self.barcos:
            if barco.nombre == nombre:
                if barco.disparar():
                    # Dibuja el disparo como una línea roja
                    x, y = barco.x, barco.y
                    if barco.rumbo == "N":
                        self.canvas.create_line(x, y, x, y - 50, fill="red", width=3)
                    elif barco.rumbo == "S":
                        self.canvas.create_line(x, y, x, y + 50, fill="red", width=3)
                    elif barco.rumbo == "E":
                        self.canvas.create_line(x, y, x + 50, y, fill="red", width=3)
                    elif barco.rumbo == "O":
                        self.canvas.create_line(x, y, x - 50, y, fill="red", width=3)
                else:
                    messagebox.showinfo("Sin municiones", f"{barco.nombre} se ha quedado sin municiones 💥")
        self.actualizar_pantalla()

    def cambiar_rumbo(self):
        nombre = self.selector.get()
        for barco in self.barcos:
            if barco.nombre == nombre:
                nuevo_rumbo = simpledialog.askstring("Rumbo", "Nuevo rumbo (N/S/E/O):")
                if nuevo_rumbo in ["N", "S", "E", "O"]:
                    barco.rumbo = nuevo_rumbo
        self.actualizar_pantalla()

    def aumentar_velocidad(self):
        nombre = self.selector.get()
        for barco in self.barcos:
            if barco.nombre == nombre:
                barco.velocidad += 1
        self.actualizar_pantalla()

    def actualizar_pantalla(self):
        self.canvas.delete("all")
        for barco in self.barcos:
            self.canvas.create_oval(barco.x - 10, barco.y - 10, barco.x + 10, barco.y + 10, fill="navy")
            self.canvas.create_text(barco.x, barco.y - 20, text=barco.nombre, fill="white")
        self.root.after(100, self.actualizar_pantalla)

# ---------------- Ejecutar Programa ---------------- #
root = tk.Tk()
app = App(root)
root.mainloop()


