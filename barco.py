class barco:
    def __init__(self,nombre, posiscionX,posicionY,velocidad,rumbo,numero_municion):
        self.nombre= nombre
        self.posicionX=posiscionX
        self.posicionY=posicionY
        self.velocidad=velocidad
        self.rumbo=rumbo
        self.numero_municion=numero_municion



    def disparar(self):
        """Dispara una flecha (si tiene)."""
        if self.numero_municion > 0:
            self.numero_municion -= 1
            print(f"{self.nombre} dispara un municion. municion restante: {self.numero_municion}")
        else:
            print(f"{self.nombre} no puede disparar: no le queda municion.")

    def __str__(self):
        return (f"Barco: {self.nombre}\n"
                f"Posición: ({self.posicionX}, {self.posicionY})\n"
                f"Velocidad: {self.velocidad} km/h\n"
                f"Rumbo: {self.rumbo}°\n"
                f"Munición: {self.numero_municion}\n")
    

    def veloz(self,nueva_velocidad):
        if 0 <= nueva_velocidad <= 20:
            self.velocidad = nueva_velocidad
            print(f"{self.nombre} ahora tiene una velocidad de {self.velocidad} km/h")
        else:
            print("La velocidad debe estar entre 0 y 20 km/h")




    def newRumbo(self, nuevo_rumbo):
        if 1 <= nuevo_rumbo <= 359:
            self.rumbo = nuevo_rumbo
            print(f"{self.nombre} ahora tiene un rumbo de {self.rumbo}°")
        else:
            print("El rumbo debe estar entre 1 y 359 grados")



if __name__=="__main__":

    barco1=barco("Santa María,",3,5,15,225,22)
    barco2=barco("La Niña,",0,0,5,333,33)
    barco3=barco("La Pinta,",8,4,7,222,11)


for barco in [barco1, barco2, barco3]:
        print("--- Estado inicial ---")
        print(barco)

        barco.disparar()
        barco.veloz(12)
        barco.newRumbo(200)

        print("--- Estado final ---")
        print(barco)
        print("----------------------------")