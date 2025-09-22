class CuentaBancaria:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, cantidad):
        if cantidad > 0:
            self.saldo += cantidad
            print(f"Se han depositado {cantidad}. Saldo actual: {self.saldo}")
        else:
            print("La cantidad a depositar debe ser mayor que cero.")

    def retirar(self, cantidad):
        if cantidad <= 0:
            print("La cantidad a retirar debe ser mayor que cero.")
        elif cantidad > self.saldo:
            print("Fondos insuficientes.")
        else:
            self.saldo -= cantidad
            print(f"Se han retirado {cantidad}. Saldo actual: {self.saldo}")

    def obtener_saldo(self):
        return self.saldo


class CuentaAhorros(CuentaBancaria):
    def __init__(self, titular, saldo=0, tasa_interes=0.02):
        super().__init__(titular, saldo)
        self.tasa_interes = tasa_interes

    def aplicar_interes(self):
        interes = self.saldo * self.tasa_interes
        self.saldo += interes
        print(f"Interés aplicado: {interes}. Nuevo saldo: {self.saldo}")


class CuentaCorriente(CuentaBancaria):
    def __init__(self, titular, saldo=0, limite_descubierto=500):
        super().__init__(titular, saldo)
        self.limite_descubierto = limite_descubierto

    def retirar(self, cantidad):
        if cantidad <= 0:
            print("La cantidad a retirar debe ser mayor que cero.")
        elif cantidad > self.saldo + self.limite_descubierto:
            print("Se excede el límite de descubierto.")
        else:
            self.saldo -= cantidad
            print(f"Se han retirado {cantidad}. Saldo actual: {self.saldo}")


# Ejemplo de uso
cuenta_ahorros = CuentaAhorros("Ana", 1000)
cuenta_ahorros.depositar(500)
cuenta_ahorros.aplicar_interes()

cuenta_corriente = CuentaCorriente("Luis", 500)
cuenta_corriente.retirar(800)
cuenta_corriente.retirar(300)
