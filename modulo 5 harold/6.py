class Rectangulo:
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto

    def area(self):
        return self.ancho * self.alto

    def perimetro(self):
        return 2 * (self.ancho + self.alto)

    def es_cuadrado(self):
        return self.ancho == self.alto

# Ejemplo de uso
rect = Rectangulo(5, 10)
print("Área:", rect.area())
print("Perímetro:", rect.perimetro())
print("¿Es cuadrado?:", rect.es_cuadrado())

rect2 = Rectangulo(7, 7)
print("Área:", rect2.area())
print("Perímetro:", rect2.perimetro())
print("¿Es cuadrado?:", rect2.es_cuadrado())
