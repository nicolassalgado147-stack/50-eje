class Libro:
    def __init__(self, titulo, autor, isbn):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponible = True

    def prestar(self):
        if self.disponible:
            self.disponible = False
            print(f'El libro "{self.titulo}" ha sido prestado.')
        else:
            print(f'El libro "{self.titulo}" no está disponible.')

    def devolver(self):
        if not self.disponible:
            self.disponible = True
            print(f'El libro "{self.titulo}" ha sido devuelto.')
        else:
            print(f'El libro "{self.titulo}" ya estaba disponible.')

# Ejemplo
libro = Libro("1984", "George Orwell", "123456789")
libro.prestar()
libro.prestar()
libro.devolver()
libro.devolver()
