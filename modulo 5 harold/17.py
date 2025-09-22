class Forma:
    def area(self):
        pass

    def perimetro(self):
        pass

class Poligono(Forma):
    def __init__(self, lados, longitudes):
        self.lados = lados
        self.longitudes = longitudes

    def perimetro(self):
        return sum(self.longitudes)

class Triangulo(Poligono):
    def __init__(self, lados):
        super().__init__(3, lados)

    def area(self):
        a, b, c = self.longitudes
        s = self.perimetro() / 2
        # Fórmula de Herón
        return (s * (s - a) * (s - b) * (s - c)) ** 0.5

class Cuadrado(Poligono):
    def __init__(self, lado):
        super().__init__(4, [lado]*4)

    def area(self):
        return self.longitudes[0] ** 2

class Pentagono(Poligono):
    def __init__(self, lado):
        super().__init__(5, [lado]*5)

    def area(self):
        import math
        lado = self.longitudes[0]
        # Área de pentágono regular
        return (5 * lado**2) / (4 * math.tan(math.pi/5))

# Ejemplo de uso
tri = Triangulo([3, 4, 5])
print(f"Área triángulo: {tri.area()}")
print(f"Perímetro triángulo: {tri.perimetro()}")

cuad = Cuadrado(5)
print(f"Área cuadrado: {cuad.area()}")
print(f"Perímetro cuadrado: {cuad.perimetro()}")

pent = Pentagono(6)
print(f"Área pentágono: {pent.area()}")
print(f"Perímetro pentágono: {pent.perimetro()}")
