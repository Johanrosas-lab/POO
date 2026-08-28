from abc import ABC, abstractmethod


class Vehiculo(ABC):
    def __init__(self, placa: str, marca: str, modelo: int):
        self.placa = placa
        self.marca = marca
        self.modelo = modelo

    @abstractmethod
    def informacion(self) -> str:
        pass


class Carro(Vehiculo):
    def __init__(self, placa: str, marca: str, modelo: int, puertas: int):
        super().__init__(placa, marca, modelo)
        self.puertas = puertas

    def informacion(self) -> str:
        return (
            f"Carro | Placa: {self.placa} | Marca: {self.marca} | "
            f"Modelo: {self.modelo} | Puertas: {self.puertas}"
        )


class Motocicleta(Vehiculo):
    def __init__(self, placa: str, marca: str, modelo: int, cilindraje: int):
        super().__init__(placa, marca, modelo)
        self.cilindraje = cilindraje

    def informacion(self) -> str:
        return (
            f"Motocicleta | Placa: {self.placa} | Marca: {self.marca} | "
            f"Modelo: {self.modelo} | Cilindraje: {self.cilindraje} cc"
        )


class GestorVehiculos:
    def __init__(self):
        self.vehiculos = []

    def registrar(self, vehiculo: Vehiculo) -> None:
        if any(v.placa == vehiculo.placa for v in self.vehiculos):
            raise ValueError("Ya existe un vehiculo con esa placa")
        self.vehiculos.append(vehiculo)

    def mostrar(self) -> None:
        if not self.vehiculos:
            print("No hay vehiculos registrados.")
            return
        for vehiculo in self.vehiculos:
            print(vehiculo.informacion())


def leer_entero(mensaje):
    try:
        return int(input(mensaje))
    except ValueError:
        raise ValueError("Debe ingresar un numero entero")


def datos_basicos():
    return (
        input("Placa: ").strip().upper(),
        input("Marca: ").strip(),
        leer_entero("Modelo: "),
    )


def main():
    gestor = GestorVehiculos()
    while True:
        print("\n=== SISTEMA DE GESTION DE VEHICULOS ===")
        print("1. Registrar carro")
        print("2. Registrar motocicleta")
        print("3. Mostrar vehiculos")
        print("0. Salir")
        opcion = input("Seleccione una opcion: ").strip()
        try:
            if opcion == "1":
                placa, marca, modelo = datos_basicos()
                gestor.registrar(Carro(placa, marca, modelo, leer_entero("Puertas: ")))
                print("Carro registrado.")
            elif opcion == "2":
                placa, marca, modelo = datos_basicos()
                gestor.registrar(Motocicleta(
                    placa, marca, modelo, leer_entero("Cilindraje (cc): ")
                ))
                print("Motocicleta registrada.")
            elif opcion == "3":
                gestor.mostrar()
            elif opcion == "0":
                break
            else:
                print("Opcion no valida.")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
