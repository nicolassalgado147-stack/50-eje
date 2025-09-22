class Materia:
    def __init__(self, nombre, peso=1):
        self.nombre = nombre
        self.peso = peso  # Peso de la materia para el promedio ponderado

class Calificacion:
    def __init__(self, materia, nota):
        self.materia = materia
        self.nota = nota

class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.calificaciones = []

    def agregar_calificacion(self, calificacion):
        self.calificaciones.append(calificacion)

    def promedio_ponderado(self):
        total_pesos = sum(c.materia.peso for c in self.calificaciones)
        if total_pesos == 0:
            return 0
        suma_ponderada = sum(c.nota * c.materia.peso for c in self.calificaciones)
        return suma_ponderada / total_pesos

# Ejemplo de uso
mat1 = Materia("Matemáticas", peso=3)
mat2 = Materia("Ciencias", peso=2)
mat3 = Materia("Historia", peso=1)

estudiante = Estudiante("Ana")
estudiante.agregar_calificacion(Calificacion(mat1, 85))
estudiante.agregar_calificacion(Calificacion(mat2, 90))
estudiante.agregar_calificacion(Calificacion(mat3, 70))

print(f"Promedio ponderado de {estudiante.nombre}: {estudiante.promedio_ponderado():.2f}")
