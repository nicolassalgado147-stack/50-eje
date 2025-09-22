class ListaTareas:
    def __init__(self):
        self.tareas = []

    def agregar(self, tarea):
        self.tareas.append({"tarea": tarea, "completada": False})

    def eliminar(self, indice):
        if 0 <= indice < len(self.tareas):
            self.tareas.pop(indice)

    def marcar_completada(self, indice):
        if 0 <= indice < len(self.tareas):
            self.tareas[indice]["completada"] = True

    def mostrar_todas(self):
        for i, t in enumerate(self.tareas):
            estado = "✔" if t["completada"] else "✘"
            print(f'{i}: [{estado}] {t["tarea"]}')


lista = ListaTareas()
lista.agregar("Estudiar Python")
lista.agregar("Hacer ejercicios")
lista.mostrar_todas()
lista.marcar_completada(0)
lista.mostrar_todas()
lista.eliminar(1)
lista.mostrar_todas()
