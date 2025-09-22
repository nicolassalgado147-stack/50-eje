from datetime import datetime, timedelta

class Libro:
    def __init__(self, titulo):
        self.titulo = titulo
        self.disponible = True

class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre
        self.prestamos = []

class Prestamo:
    multa_diaria = 2

    def __init__(self, libro, usuario, fecha_prestamo, dias=14):
        if not libro.disponible:
            raise Exception("Libro no disponible")
        self.libro = libro
        self.usuario = usuario
        self.fecha_prestamo = fecha_prestamo
        self.fecha_vencimiento = fecha_prestamo + timedelta(days=dias)
        self.fecha_devolucion = None
        libro.disponible = False
        usuario.prestamos.append(self)

    def devolver(self, fecha_devolucion):
        self.fecha_devolucion = fecha_devolucion
        self.libro.disponible = True

    def multa(self):
        if self.fecha_devolucion is None:
            return 0
        dias = (self.fecha_devolucion - self.fecha_vencimiento).days
        return max(0, dias * self.multa_diaria)

# Uso
libro = Libro("1984")
usuario = Usuario("Ana")
prestamo = Prestamo(libro, usuario, datetime(2025, 9, 1))
prestamo.devolver(datetime(2025, 9, 20))
print(f"Multa: ${prestamo.multa()}")
