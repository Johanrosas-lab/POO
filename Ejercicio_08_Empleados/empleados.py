from abc import ABC, abstractmethod


class Empleado(ABC):
    def __init__(self, nombre: str, identificacion: str, cargo: str):
        self.nombre = nombre
        self.identificacion = identificacion
        self.cargo = cargo

    @abstractmethod
    def calcular_salario(self) -> float:
        pass

    def informacion(self) -> str:
        return (
            f"{self.identificacion} | {self.nombre} | {self.cargo} | "
            f"Salario: ${self.calcular_salario():,.2f}"
        )


class EmpleadoFijo(Empleado):
    def __init__(self, nombre: str, identificacion: str, cargo: str, salario_mensual: float):
        super().__init__(nombre, identificacion, cargo)
        self.salario_mensual = float(salario_mensual)

    def calcular_salario(self) -> float:
        return self.salario_mensual


class EmpleadoPorHoras(Empleado):
    def __init__(self, nombre: str, identificacion: str, cargo: str,
                 horas_trabajadas: float, valor_hora: float):
        super().__init__(nombre, identificacion, cargo)
        self.horas_trabajadas = float(horas_trabajadas)
        self.valor_hora = float(valor_hora)

    def calcular_salario(self) -> float:
        return self.horas_trabajadas * self.valor_hora


class GestorEmpleados:
    def __init__(self):
        self.empleados = []

    def registrar(self, empleado: Empleado):
        if any(e.identificacion == empleado.identificacion for e in self.empleados):
            raise ValueError("La identificacion ya esta registrada")
        self.empleados.append(empleado)

    def mostrar_todos(self):
        if not self.empleados:
            print("No hay empleados registrados.")
            return
        for empleado in self.empleados:
            print(empleado.informacion())


def leer_float(mensaje):
    try:
        return float(input(mensaje))
    except ValueError:
        raise ValueError("Debe ingresar un numero valido")


def datos_empleado():
    return (
        input("Nombre: ").strip(),
        input("Identificacion: ").strip(),
        input("Cargo: ").strip(),
    )


def main():
    gestor = GestorEmpleados()
    while True:
        print("\n=== SISTEMA DE GESTION DE EMPLEADOS ===")
        print("1. Registrar empleado fijo")
        print("2. Registrar empleado por horas")
        print("3. Mostrar empleados")
        print("0. Salir")
        opcion = input("Seleccione una opcion: ").strip()
        try:
            if opcion == "1":
                nombre, identificacion, cargo = datos_empleado()
                gestor.registrar(EmpleadoFijo(
                    nombre, identificacion, cargo, leer_float("Salario mensual: ")
                ))
                print("Empleado fijo registrado.")
            elif opcion == "2":
                nombre, identificacion, cargo = datos_empleado()
                gestor.registrar(EmpleadoPorHoras(
                    nombre, identificacion, cargo,
                    leer_float("Horas trabajadas: "),
                    leer_float("Valor por hora: "),
                ))
                print("Empleado por horas registrado.")
            elif opcion == "3":
                gestor.mostrar_todos()
            elif opcion == "0":
                break
            else:
                print("Opcion no valida.")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
