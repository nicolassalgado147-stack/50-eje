class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def descripcion(self):
        return f"{self.marca} {self.modelo}"

class Carro(Vehiculo):
    def __init__(self, marca, modelo, num_puertas):
        super().__init__(marca, modelo)
        self.num_puertas = num_puertas

    def descripcion(self):
        return f"Carro: {super().descripcion()}, Puertas: {self.num_puertas}"

class Motocicleta(Vehiculo):
    def __init__(self, marca, modelo, tipo):
        super().__init__(marca, modelo)
        self.tipo = tipo

    def descripcion(self):
        return f"Motocicleta: {super().descripcion()}, Tipo: {self.tipo}"

class Bicicleta(Vehiculo):
    def __init__(self, marca, modelo, tiene_cambio):
        super().__init__(marca, modelo)
        self.tiene_cambio = tiene_cambio

    def descripcion(self):
        cambio = "con cambio" if self.tiene_cambio else "sin cambio"
        return f"Bicicleta: {super().descripcion()}, {cambio}"

# Ejemplo de uso
carro = Carro("Toyota", "Corolla", 4)
moto = Motocicleta("Honda", "CBR600", "Deportiva")
bici = Bicicleta("Giant", "Escape 3", True)

print(carro.descripcion())
print(moto.descripcion())
print(bici.descripcion())
