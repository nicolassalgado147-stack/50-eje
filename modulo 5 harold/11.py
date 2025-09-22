class Reloj:
    def __init__(self, horas=0, minutos=0, segundos=0):
        self.horas = horas
        self.minutos = minutos
        self.segundos = segundos

    def avanzar_segundo(self):
        self.segundos += 1
        if self.segundos >= 60:
            self.segundos = 0
            self.minutos += 1
        if self.minutos >= 60:
            self.minutos = 0
            self.horas += 1
        if self.horas >= 24:
            self.horas = 0

    def mostrar(self):
        return f"{self.horas:02d}:{self.minutos:02d}:{self.segundos:02d}"

# Ejemplo de uso
reloj = Reloj(23, 59, 58)
print(reloj.mostrar())
reloj.avanzar_segundo()
print(reloj.mostrar())
reloj.avanzar_segundo()
print(reloj.mostrar())
