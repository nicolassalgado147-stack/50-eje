class Cliente:
    def __init__(self, nombre):
        self.nombre = nombre

class DetallePedido:
    def __init__(self, producto, cantidad):
        self.producto = producto
        self.cantidad = cantidad

class Pedido:
    ESTADOS = ['pendiente', 'enviado', 'entregado']

    def __init__(self, cliente):
        self.cliente = cliente
        self.detalles = []
        self.estado = 'pendiente'

    def agregar_detalle(self, producto, cantidad):
        self.detalles.append(DetallePedido(producto, cantidad))

    def cambiar_estado(self, nuevo_estado):
        if nuevo_estado in self.ESTADOS:
            self.estado = nuevo_estado

    def mostrar_pedido(self):
        print(f"Pedido de: {self.cliente.nombre}, Estado: {self.estado}")
        for d in self.detalles:
            print(f"{d.cantidad} x {d.producto}")

# Ejemplo
c = Cliente("Ana")
p = Pedido(c)
p.agregar_detalle("Camisa", 2)
p.agregar_detalle("Pantalón", 1)
p.cambiar_estado("enviado")
p.mostrar_pedido()
