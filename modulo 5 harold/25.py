class Categoria:
    def __init__(self, nombre):
        self.nombre = nombre

    def __str__(self):
        return self.nombre

class Producto:
    def __init__(self, id_producto, nombre, categoria, precio, stock):
        self.id_producto = id_producto
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.stock = stock

    def __str__(self):
        return f"{self.nombre} ({self.categoria}) - ${self.precio}, Stock: {self.stock}"

class Inventario:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def buscar_por_nombre(self, nombre):
        return [p for p in self.productos if nombre.lower() in p.nombre.lower()]

    def reporte_stock_bajo(self, umbral):
        return [p for p in self.productos if p.stock <= umbral]

    def mostrar_productos(self):
        for producto in self.productos:
            print(producto)

# Ejemplo de uso
cat1 = Categoria("Electronica")
cat2 = Categoria("Ropa")

prod1 = Producto(1, "Smartphone", cat1, 500, 10)
prod2 = Producto(2, "Televisor", cat1, 800, 3)
prod3 = Producto(3, "Camisa", cat2, 20, 25)

inventario = Inventario()
inventario.agregar_producto(prod1)
inventario.agregar_producto(prod2)
inventario.agregar_producto(prod3)

print("Todos los productos:")
inventario.mostrar_productos()

print("\nBuscar productos con 'smart':")
for p in inventario.buscar_por_nombre("smart"):
    print(p)

print("\nProductos con stock bajo (<=5):")
for p in inventario.reporte_stock_bajo(5):
    print(p)
