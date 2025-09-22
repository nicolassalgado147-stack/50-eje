import random

class Dado:
    def __init__(self, caras=6):
        self.caras = caras
        self.lanzamientos = []

    def lanzar(self):
        resultado = random.randint(1, self.caras)
        self.lanzamientos.append(resultado)
        return resultado

    def estadisticas(self):
        from collections import Counter
        conteo = Counter(self.lanzamientos)
        for valor in range(1, self.caras+1):
            print(f"{valor}: {conteo.get(valor, 0)} veces")

# Ejemplo de uso
dado = Dado(6)
for _ in range(10):
    print("Lanzamiento:", dado.lanzar())

print("Estadísticas:")
dado.estadisticas()
