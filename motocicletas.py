class Motocicleta:
    def __init__(self, marca, modelo, color, velocidad):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.velocidad = velocidad

    def acelerar(self):
        self.velocidad += 10
        print(f"La motocicleta {self.marca} {self.modelo} acelera a {self.velocidad} km/h.")

    def frenar(self):
        self.velocidad = 0
        print(f"La motocicleta {self.marca} {self.modelo} ha frenado.")

    def mostrar_informacion(self):
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Color:", self.color)
        print("Velocidad:", self.velocidad, "km/h")
        print("--------------------------")


# Crear dos objetos de la clase Motocicleta
moto1 = Motocicleta("Bajaj", "Pulsar 135", "Negro", 40)
moto2 = Motocicleta("Yamaha", "FZ 150", "Azul", 60)

# Mostrar información de las motocicletas
print("MOTOCICLETA 1")
moto1.mostrar_informacion()

print("MOTOCICLETA 2")
moto2.mostrar_informacion()

# Utilizar los métodos
moto1.acelerar()
moto2.frenar()