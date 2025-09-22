class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.progreso = {}

    def avanzar_clase(self, clase):
        self.progreso[clase] = self.progreso.get(clase, 0) + 1

class Profesor:
    def __init__(self, nombre):
        self.nombre = nombre

class Clase:
    def __init__(self, nombre, instrumento, horario, profesor):
        self.nombre = nombre
        self.instrumento = instrumento
        self.horario = horario
        self.profesor = profesor

# Ejemplo
prof = Profesor("Carlos")
clase = Clase("Guitarra Básica", "Guitarra", "Lunes 6pm", prof)
est = Estudiante("Ana")
est.avanzar_clase(clase.nombre)

print(est.nombre, est.progreso)
print(clase.nombre, clase.instrumento, clase.horario, clase.profesor.nombre)
