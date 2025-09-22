class Producto:
    def __init__(self, codigo, nombre, precio, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def aplicar_descuento(self, porcentaje):
        descuento = self.precio * porcentaje / 100
        self.precio -= descuento
        print(f"Precio con descuento aplicado: {self.precio:.2f}")

# Ejemplo de uso
producto1 = Producto("001", "Camisa", 50.0, 20)
print(f"Precio original: {producto1.precio}")
producto1.aplicar_descuento(10)  # Aplica 10% de descuento
