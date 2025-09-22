class Vehiculo:
    def __init__(self, placa, capacidad):
        self.placa = placa
        self.capacidad = capacidad

class Ruta:
    def __init__(self, origen, destino, horarios):
        self.origen = origen
        self.destino = destino
        self.horarios = horarios  # lista de horas strings

class Pasajero:
    def __init__(self, nombre):
        self.nombre = nombre

# Ejemplo
v = Vehiculo("XYZ123", 40)
r = Ruta("A", "B", ["08:00", "12:00", "16:00"])
p = Pasajero("Luis")

print(v.placa, r.origen, r.destino, r.horarios, p.nombre)
