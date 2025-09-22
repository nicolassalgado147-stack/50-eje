import math

class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2

    def circunferencia(self):
        return 2 * math.pi * self.radio

    def es_mayor_que(self, otro_circulo):
        return self.radio > otro_circulo.radio

# Ejemplo de uso
c1 = Circulo(5)
c2 = Circulo(3)

print("Área c1:", c1.area())
print("Circunferencia c1:", c1.circunferencia())
print("¿c1 es mayor que c2?:", c1.es_mayor_que(c2))
