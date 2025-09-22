class Empleado:
    def __init__(self, nombre, salario_base):
        self.nombre = nombre
        self.salario_base = salario_base

    def calcular_salario(self):
        return self.salario_base

class EmpleadoTiempoCompleto(Empleado):
    def calcular_salario(self):
        return self.salario_base

class EmpleadoMedioTiempo(Empleado):
    def calcular_salario(self):
        return self.salario_base * 0.5

# Ejemplo de uso
emp1 = EmpleadoTiempoCompleto("Ana", 2000)
emp2 = EmpleadoMedioTiempo("Luis", 2000)

print(f"{emp1.nombre} gana {emp1.calcular_salario()} por tiempo completo")
print(f"{emp2.nombre} gana {emp2.calcular_salario()} por medio tiempo")
