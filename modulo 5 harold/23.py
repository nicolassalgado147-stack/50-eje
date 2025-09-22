import random

class Carta:
    palos = ['Corazones', 'Diamantes', 'Tréboles', 'Picas']
    valores = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']

    def __init__(self, palo, valor):
        self.palo = palo
        self.valor = valor

    def __str__(self):
        return f"{self.valor} de {self.palo}"

class Baraja:
    def __init__(self):
        self.cartas = [Carta(palo, valor) for palo in Carta.palos for valor in Carta.valores]

    def barajar(self):
        random.shuffle(self.cartas)

    def repartir(self, mano, n=1):
        for _ in range(n):
            if not self.cartas:
                return
            mano.agregar_carta(self.cartas.pop())

class Mano:
    def __init__(self, nombre):
        self.nombre = nombre
        self.cartas = []

    def agregar_carta(self, carta):
        self.cartas.append(carta)

    def mostrar(self):
        print(f"Mano de {self.nombre}:")
        for carta in self.cartas:
            print(carta)

# Ejemplo de uso
baraja = Baraja()
baraja.barajar()

mano1 = Mano("Jugador 1")
mano2 = Mano("Jugador 2")

baraja.repartir(mano1, 5)
baraja.repartir(mano2, 5)

mano1.mostrar()
mano2.mostrar()

mano2.mostrar()
