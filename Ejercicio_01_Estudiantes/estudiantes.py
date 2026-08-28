class Estudiante:
    def __init__(self, nombre: str, identificacion: str, programa: str):
        self.nombre = nombre
        self.identificacion = identificacion
        self.programa = programa
        self.__notas = []

    @property
    def notas(self):
        return self.__notas.copy()

    def registrar_nota(self, nota: float) -> None:
        if 0 <= nota <= 5:
            self.__notas.append(nota)
        else:
            raise ValueError("La nota debe estar entre 0.0 y 5.0")

    def calcular_promedio(self) -> float:
        return sum(self.__notas) / len(self.__notas) if self.__notas else 0.0

    def estado_academico(self) -> str:
        return "Aprobado" if self.calcular_promedio() >= 3.0 else "No aprobado"

    def resumen(self) -> str:
        notas = ", ".join(f"{n:.1f}" for n in self.__notas) or "Sin notas"
        return (
            f"{self.identificacion} | {self.nombre} | {self.programa} | "
            f"Notas: {notas} | Promedio: {self.calcular_promedio():.2f} | "
            f"Estado: {self.estado_academico()}"
        )


class GestorEstudiantes:
    def __init__(self):
        self.estudiantes = {}

    def registrar(self, estudiante: Estudiante) -> None:
        if estudiante.identificacion in self.estudiantes:
            raise ValueError("Ya existe un estudiante con esa identificacion")
        self.estudiantes[estudiante.identificacion] = estudiante

    def buscar(self, identificacion: str):
        return self.estudiantes.get(identificacion)

    def listar(self) -> None:
        if not self.estudiantes:
            print("No hay estudiantes registrados.")
            return
        for estudiante in self.estudiantes.values():
            print(estudiante.resumen())


def leer_nota() -> float:
    while True:
        try:
            return float(input("Nota (0.0 - 5.0): "))
        except ValueError:
            print("Ingrese un numero valido.")


def main():
    gestor = GestorEstudiantes()
    while True:
        print("\n=== SISTEMA DE GESTION DE ESTUDIANTES ===")
        print("1. Registrar estudiante")
        print("2. Registrar nota")
        print("3. Consultar estudiante")
        print("4. Listar estudiantes")
        print("0. Salir")
        opcion = input("Seleccione una opcion: ").strip()

        try:
            if opcion == "1":
                nombre = input("Nombre: ").strip()
                identificacion = input("Identificacion: ").strip()
                programa = input("Programa: ").strip()
                gestor.registrar(Estudiante(nombre, identificacion, programa))
                print("Estudiante registrado correctamente.")
            elif opcion == "2":
                identificacion = input("Identificacion: ").strip()
                estudiante = gestor.buscar(identificacion)
                if not estudiante:
                    print("Estudiante no encontrado.")
                    continue
                estudiante.registrar_nota(leer_nota())
                print("Nota registrada.")
            elif opcion == "3":
                estudiante = gestor.buscar(input("Identificacion: ").strip())
                print(estudiante.resumen() if estudiante else "Estudiante no encontrado.")
            elif opcion == "4":
                gestor.listar()
            elif opcion == "0":
                break
            else:
                print("Opcion no valida.")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
