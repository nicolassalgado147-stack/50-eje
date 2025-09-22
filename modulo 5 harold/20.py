class Instrumento:
    def tocar(self):
        pass

class Guitarra(Instrumento):
    def tocar(self):
        print("Tocando acordes en la guitarra.")

class Piano(Instrumento):
    def tocar(self):
        print("Tocando melodías en el piano.")

class Bateria(Instrumento):
    def tocar(self):
        print("Tocando el ritmo en la batería.")

# Ejemplo de uso
instrumentos = [Guitarra(), Piano(), Bateria()]
for instrumento in instrumentos:
    instrumento.tocar()
