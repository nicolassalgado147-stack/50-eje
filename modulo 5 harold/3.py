class CuentaBanco:
    def __init__(self, saldo_inicial=0):
        self.__saldo = saldo_inicial

    def depositar(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad
            return f"Depósito exitoso. Nuevo saldo: ${self.__saldo}"
        return "Cantidad inválida para depositar"

    def retirar(self, cantidad):
        if 0 < cantidad <= self.__saldo:
            self.__saldo -= cantidad
            return f"Retiro exitoso. Nuevo saldo: ${self.__saldo}"
        return "Fondos insuficientes o cantidad inválida"

    def consultar_saldo(self):
        return f"Saldo actual: ${self.__saldo}"

# Ejemplo de uso
cuenta = CuentaBanco(100)
print(cuenta.consultar_saldo())
print(cuenta.depositar(50))
print(cuenta.retirar(30))
print(cuenta.retirar(200))
print(cuenta.consultar_saldo())