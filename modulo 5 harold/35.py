class Candidato:
    def __init__(self, nombre):
        self.nombre = nombre
        self.votos = 0

class Votante:
    def __init__(self, id_votante):
        self.id = id_votante

class Eleccion:
    def __init__(self, candidatos):
        self.candidatos = {c.nombre: c for c in candidatos}
        self.votantes = set()

    def votar(self, votante, nombre_candidato):
        if votante.id in self.votantes:
            print(f"Votante {votante.id} ya votó.")
            return
        if nombre_candidato not in self.candidatos:
            print(f"Candidato {nombre_candidato} no válido.")
            return
        self.candidatos[nombre_candidato].votos += 1
        self.votantes.add(votante.id)
        print(f"{votante.id} votó por {nombre_candidato}")

    def resultados(self):
        for c in self.candidatos.values():
            print(f"{c.nombre}: {c.votos} votos")

# Ejemplo de uso
c1 = Candidato("Ana")
c2 = Candidato("Luis")
elec = Eleccion([c1, c2])

v1 = Votante(1)
v2 = Votante(2)
v3 = Votante(1)  # Mismo votante intentando votar de nuevo

elec.votar(v1, "Ana")
elec.votar(v2, "Luis")
elec.votar(v3, "Ana")  # No debería contar
elec.resultados()
