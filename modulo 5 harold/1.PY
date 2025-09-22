class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def presentarse(self):
        print(f"Hola, soy {self.nombre}, soy un(a) {self.especie} y tengo {self.edad} años.")

# Instanciando 3 mascotas diferentes
mascota1 = Mascota("Firulais", "perro", 5)
mascota2 = Mascota("Mimi", "gato", 3)
mascota3 = Mascota("Nemo", "pez", 1)

# Mostrar presentación de cada mascota
mascota1.presentarse()
mascota2.presentarse()
mascota3.presentarse()
