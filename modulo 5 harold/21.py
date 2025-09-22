class ProductoCarrito:
    def __init__(self, nombre, precio, cantidad=1, descuento=0):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
        self.descuento = descuento  # Porcentaje descuento (0-100)

    def precio_total(self):
        total = self.precio * self.cantidad
        descuento_valor = total * self.descuento / 100
        return total - descuento_valor

class CarritoCompras:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def total_carrito(self):
        return sum(p.precio_total() for p in self.productos)

# Ejemplo de uso
producto1 = ProductoCarrito("Camisa", 20, cantidad=2, descuento=10)
producto2 = ProductoCarrito("Pantalón", 40, cantidad=1)

carrito = CarritoCompras()
carrito.agregar_producto(producto1)
carrito.agregar_producto(producto2)

print(f"Total del carrito: ${carrito.total_carrito():.2f}")
