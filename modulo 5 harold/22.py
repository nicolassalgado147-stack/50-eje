class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre
        self.permisos = []

    def mostrar_permisos(self):
        print(f"Usuario {self.nombre} tiene permisos: {', '.join(self.permisos)}")

class Administrador(Usuario):
    def __init__(self, nombre):
        super().__init__(nombre)
        self.permisos = ["crear", "leer", "actualizar", "eliminar"]

class Cliente(Usuario):
    def __init__(self, nombre):
        super().__init__(nombre)
        self.permisos = ["leer", "comprar"]

class Moderador(Usuario):
    def __init__(self, nombre):
        super().__init__(nombre)
        self.permisos = ["leer", "moderar comentarios"]

# Ejemplo de uso
admin = Administrador("Ana")
cliente = Cliente("Luis")
moderador = Moderador("Carlos")

admin.mostrar_permisos()
cliente.mostrar_permisos()
moderador.mostrar_permisos()
