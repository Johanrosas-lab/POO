from datetime import datetime


class CuentaBancaria:
    def __init__(self, titular: str, numero_cuenta: str, saldo_inicial: float = 0.0):
        if saldo_inicial < 0:
            raise ValueError("El saldo inicial no puede ser negativo")
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.__saldo = float(saldo_inicial)
        self.__movimientos = []
        if saldo_inicial:
            self.__registrar_movimiento("Saldo inicial", saldo_inicial)

    @property
    def saldo(self) -> float:
        return self.__saldo

    def __registrar_movimiento(self, tipo: str, valor: float) -> None:
        self.__movimientos.append((datetime.now(), tipo, valor, self.__saldo))

    def consignar(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError("La consignacion debe ser mayor que cero")
        self.__saldo += valor
        self.__registrar_movimiento("Consignacion", valor)

    def retirar(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError("El retiro debe ser mayor que cero")
        if valor > self.__saldo:
            raise ValueError("Fondos insuficientes")
        self.__saldo -= valor
        self.__registrar_movimiento("Retiro", -valor)

    def consultar_saldo(self) -> float:
        return self.__saldo

    def mostrar_movimientos(self) -> None:
        if not self.__movimientos:
            print("No existen movimientos.")
            return
        for fecha, tipo, valor, saldo in self.__movimientos:
            print(
                f"{fecha:%Y-%m-%d %H:%M:%S} | {tipo:<13} | "
                f"${valor:,.2f} | Saldo: ${saldo:,.2f}"
            )


def leer_valor(mensaje: str) -> float:
    try:
        return float(input(mensaje))
    except ValueError:
        raise ValueError("Debe ingresar un valor numerico")


def main():
    print("=== CREACION DE CUENTA ===")
    titular = input("Titular: ").strip()
    numero = input("Numero de cuenta: ").strip()
    saldo = leer_valor("Saldo inicial: ")
    cuenta = CuentaBancaria(titular, numero, saldo)

    while True:
        print("\n=== CUENTA BANCARIA ===")
        print("1. Consignar")
        print("2. Retirar")
        print("3. Consultar saldo")
        print("4. Mostrar movimientos")
        print("0. Salir")
        opcion = input("Seleccione una opcion: ").strip()
        try:
            if opcion == "1":
                cuenta.consignar(leer_valor("Valor a consignar: "))
                print("Consignacion exitosa.")
            elif opcion == "2":
                cuenta.retirar(leer_valor("Valor a retirar: "))
                print("Retiro exitoso.")
            elif opcion == "3":
                print(f"Saldo disponible: ${cuenta.consultar_saldo():,.2f}")
            elif opcion == "4":
                cuenta.mostrar_movimientos()
            elif opcion == "0":
                break
            else:
                print("Opcion no valida.")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
