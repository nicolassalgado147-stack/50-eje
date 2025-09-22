class ContadorTexto:
    def __init__(self, texto):
        self.texto = texto

    def contar_palabras(self):
        return len(self.texto.split())

    def contar_caracteres(self):
        return len(self.texto)

    def contar_lineas(self):
        return self.texto.count('\n') + 1 if self.texto else 0

# Ejemplo de uso
texto = """Hola mundo
Esta es una prueba
De contador de texto"""

contador = ContadorTexto(texto)
print("Palabras:", contador.contar_palabras())
print("Caracteres:", contador.contar_caracteres())
print("Líneas:", contador.contar_lineas())
