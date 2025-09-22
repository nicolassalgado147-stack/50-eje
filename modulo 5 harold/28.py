from datetime import datetime

class Libro:
    def __init__(self, isbn, titulo, autor, año):
        self.isbn = isbn
        self.titulo = titulo
        self.autor = autor
        self.año = año
        self.disponible = True
        self.fecha_prestamo = None
        self.usuario_actual = None

    def prestar(self, usuario):
        if self.disponible:
            self.disponible = False
            self.fecha_prestamo = datetime.now()
            self.usuario_actual = usuario
            return f"Libro prestado a {usuario}"
        return "Libro no disponible"

    def devolver(self):
        if not self.disponible:
            usuario = self.usuario_actual
            self.disponible = True
            self.fecha_prestamo = None
            self.usuario_actual = None
            return f"Libro devuelto por {usuario}"
        return "El libro ya está disponible"

    def dias_prestado(self):
        if self.fecha_prestamo:
            return (datetime.now() - self.fecha_prestamo).days
        return 0

class Biblioteca:
    def __init__(self, nombre):
        self.nombre = nombre
        self.libros = {}
        self.usuarios = set()

    def agregar_libro(self, libro):
        self.libros[libro.isbn] = libro

    def registrar_usuario(self, usuario):
        self.usuarios.add(usuario)

    def buscar_libros(self, **criterios):
        resultados = []
        for libro in self.libros.values():
            coincide = True
            for campo, valor in criterios.items():
                if hasattr(libro, campo):
                    if valor.lower() not in getattr(libro, campo).lower():
                        coincide = False
                        break
            if coincide:
                resultados.append(libro)
        return resultados

    def libros_vencidos(self, dias_limite=14):
        vencidos = []
        for libro in self.libros.values():
            if not libro.disponible and libro.dias_prestado() > dias_limite:
                vencidos.append(libro)
        return vencidos

# Ejemplo de uso funcional
if __name__ == "__main__":
    biblio = Biblioteca("Central")
    libro1 = Libro("001", "Python Básico", "Ana Ruiz", 2020)
    libro2 = Libro("002", "Ciencia de Datos", "Luis Pérez", 2021)
    libro3 = Libro("003", "Literatura Universal", "Gabriel García", 1995)

    biblio.agregar_libro(libro1)
    biblio.agregar_libro(libro2)
    biblio.agregar_libro(libro3)

    biblio.registrar_usuario("maria")
    biblio.registrar_usuario("juan")

    print(libro1.prestar("maria"))
    print(libro2.prestar("juan"))
    print(libro1.devolver())
    print(libro1.prestar("juan"))

    print("\nBuscar libros por autor 'Luis':")
    for l in biblio.buscar_libros(autor="Luis"):
        print(f"- {l.titulo} ({l.autor})")

    print("\nLibros vencidos (simulación):")
    # Simular libro vencido
    libro2.fecha_prestamo = datetime.now().replace(year=2020)
    for l in biblio.libros_vencidos(dias_limite=14):
        print(f"- {l.titulo} prestado a {l.usuario_actual} hace {l.dias_prestado()} días")