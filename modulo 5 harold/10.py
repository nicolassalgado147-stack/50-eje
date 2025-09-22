class Contacto:
    def __init__(self, nombre, telefono, email):
        self.nombre = nombre
        self.telefono = telefono
        self.email = email

    def __str__(self):
        return f"Nombre: {self.nombre}, Tel: {self.telefono}, Email: {self.email}"

class Agenda:
    def __init__(self):
        self.contactos = []

    def agregar_contacto(self, contacto):
        self.contactos.append(contacto)

    def buscar_por_nombre(self, nombre):
        resultados = [c for c in self.contactos if c.nombre.lower() == nombre.lower()]
        if resultados:
            for c in resultados:
                print(c)
        else:
            print("No se encontró contacto con ese nombre.")

# Ejemplo de uso
agenda = Agenda()
agenda.agregar_contacto(Contacto("Ana", "123456789", "ana@email.com"))
agenda.agregar_contacto(Contacto("Luis", "987654321", "luis@email.com"))
agenda.agregar_contacto(Contacto("Ana", "555555555", "ana2@email.com"))

print("Buscar contacto 'Ana':")
agenda.buscar_por_nombre("Ana")

print("\nBuscar contacto 'Juan':")
agenda.buscar_por_nombre("Juan")
