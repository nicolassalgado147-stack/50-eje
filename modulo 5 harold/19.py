class ElementoSistema:
    def __init__(self, nombre):
        self.nombre = nombre

    def mostrar(self, indent=0):
        pass

class Archivo(ElementoSistema):
    def __init__(self, nombre, tamaño):
        super().__init__(nombre)
        self.tamaño = tamaño

    def mostrar(self, indent=0):
        print("  " * indent + f"Archivo: {self.nombre} ({self.tamaño} KB)")

class Carpeta(ElementoSistema):
    def __init__(self, nombre):
        super().__init__(nombre)
        self.elementos = []

    def agregar(self, elemento):
        self.elementos.append(elemento)

    def mostrar(self, indent=0):
        print("  " * indent + f"Carpeta: {self.nombre}")
        for elem in self.elementos:
            elem.mostrar(indent + 1)

# Ejemplo de uso
root = Carpeta("Raiz")
archivo1 = Archivo("archivo1.txt", 120)
archivo2 = Archivo("archivo2.doc", 340)
subcarpeta = Carpeta("Documentos")

root.agregar(archivo1)
root.agregar(subcarpeta)
subcarpeta.agregar(archivo2)

root.mostrar()
