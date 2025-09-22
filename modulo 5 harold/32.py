class Paciente:
    def __init__(self, nombre):
        self.nombre = nombre
        self.historial = []

class Doctor:
    def __init__(self, nombre):
        self.nombre = nombre
        self.citas = []

class Cita:
    def __init__(self, paciente, doctor, fecha):
        self.paciente = paciente
        self.doctor = doctor
        self.fecha = fecha
        doctor.citas.append(self)

# Ejemplo
pac = Paciente("Ana")
doc = Doctor("Dr. Lopez")
cita = Cita(pac, doc, "2025-09-22 10:00")

print(pac.nombre, doc.nombre, cita.fecha)
