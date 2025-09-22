class Estudiante:
    def __init__(self, nombre, edad, calificaciones):
        self.nombre = nombre
        self.edad = edad
        self.calificaciones = calificaciones

    def promedio(self):
        if len(self.calificaciones) == 0:
            return 0
        return sum(self.calificaciones) / len(self.calificaciones)

# Ejemplo de uso
estudiante1 = Estudiante("Ana", 20, [8, 7.5, 9, 10])
print(f"Promedio de {estudiante1.nombre}: {estudiante1.promedio()}")
