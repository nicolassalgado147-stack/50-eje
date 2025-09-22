class Personaje:
    def __init__(self, nombre, salud):
        self.nombre = nombre
        self.salud = salud
        self.exp = 0

    def atacar(self, enemigo, dano):
        enemigo.salud -= dano
        self.exp += 10
        print(f"{self.nombre} atacó a {enemigo.nombre} con {dano} daño")

    def esta_vivo(self):
        return self.salud > 0

# Uso
p1 = Personaje("Héroe", 100)
p2 = Personaje("Enemigo", 80)

p1.atacar(p2, 30)
print(f"Salud de {p2.nombre}: {p2.salud}")
