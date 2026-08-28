class Profesor:
    def __init__(self, identificacion: str, nombre: str):
        self.identificacion = identificacion
        self.nombre = nombre

    def __str__(self):
        return f"{self.identificacion} | {self.nombre}"


class Estudiante:
    def __init__(self, identificacion: str, nombre: str):
        self.identificacion = identificacion
        self.nombre = nombre
        self.calificaciones = {}

    def registrar_calificacion(self, codigo_curso: str, nota: float):
        if not 0 <= nota <= 5:
            raise ValueError("La calificacion debe estar entre 0.0 y 5.0")
        self.calificaciones.setdefault(codigo_curso, []).append(nota)

    def promedio_curso(self, codigo_curso: str) -> float:
        notas = self.calificaciones.get(codigo_curso, [])
        return sum(notas) / len(notas) if notas else 0.0


class Curso:
    def __init__(self, codigo: str, nombre: str):
        self.codigo = codigo
        self.nombre = nombre
        self.profesor = None
        self.estudiantes = {}

    def asignar_profesor(self, profesor: Profesor):
        self.profesor = profesor

    def matricular(self, estudiante: Estudiante):
        self.estudiantes[estudiante.identificacion] = estudiante

    def registrar_calificacion(self, identificacion: str, nota: float):
        estudiante = self.estudiantes.get(identificacion)
        if not estudiante:
            raise ValueError("El estudiante no esta matriculado en este curso")
        estudiante.registrar_calificacion(self.codigo, nota)

    def informacion(self):
        profesor = self.profesor.nombre if self.profesor else "Sin asignar"
        print(f"\nCurso: {self.codigo} - {self.nombre}")
        print(f"Profesor: {profesor}")
        if not self.estudiantes:
            print("Sin estudiantes matriculados.")
        for estudiante in self.estudiantes.values():
            print(
                f"{estudiante.identificacion} | {estudiante.nombre} | "
                f"Promedio: {estudiante.promedio_curso(self.codigo):.2f}"
            )


class SistemaCursos:
    def __init__(self):
        self.cursos = {}
        self.profesores = {}
        self.estudiantes = {}

    def crear_curso(self, curso: Curso):
        if curso.codigo in self.cursos:
            raise ValueError("El curso ya existe")
        self.cursos[curso.codigo] = curso

    def registrar_profesor(self, profesor: Profesor):
        self.profesores[profesor.identificacion] = profesor

    def registrar_estudiante(self, estudiante: Estudiante):
        self.estudiantes[estudiante.identificacion] = estudiante


def leer_nota():
    try:
        return float(input("Calificacion: "))
    except ValueError:
        raise ValueError("Debe ingresar una calificacion numerica")


def main():
    sistema = SistemaCursos()
    while True:
        print("\n=== SISTEMA DE GESTION DE CURSOS ===")
        print("1. Crear curso")
        print("2. Registrar profesor")
        print("3. Registrar estudiante")
        print("4. Asignar profesor a curso")
        print("5. Matricular estudiante")
        print("6. Registrar calificacion")
        print("7. Mostrar informacion de curso")
        print("0. Salir")
        opcion = input("Seleccione una opcion: ").strip()
        try:
            if opcion == "1":
                sistema.crear_curso(Curso(input("Codigo: ").strip().upper(), input("Nombre: ").strip()))
                print("Curso creado.")
            elif opcion == "2":
                profesor = Profesor(input("Identificacion: ").strip(), input("Nombre: ").strip())
                sistema.registrar_profesor(profesor)
                print("Profesor registrado.")
            elif opcion == "3":
                estudiante = Estudiante(input("Identificacion: ").strip(), input("Nombre: ").strip())
                sistema.registrar_estudiante(estudiante)
                print("Estudiante registrado.")
            elif opcion == "4":
                curso = sistema.cursos.get(input("Codigo del curso: ").strip().upper())
                profesor = sistema.profesores.get(input("Identificacion del profesor: ").strip())
                if not curso or not profesor:
                    raise ValueError("Curso o profesor no encontrado")
                curso.asignar_profesor(profesor)
                print("Profesor asignado.")
            elif opcion == "5":
                curso = sistema.cursos.get(input("Codigo del curso: ").strip().upper())
                estudiante = sistema.estudiantes.get(input("Identificacion del estudiante: ").strip())
                if not curso or not estudiante:
                    raise ValueError("Curso o estudiante no encontrado")
                curso.matricular(estudiante)
                print("Estudiante matriculado.")
            elif opcion == "6":
                curso = sistema.cursos.get(input("Codigo del curso: ").strip().upper())
                if not curso:
                    raise ValueError("Curso no encontrado")
                curso.registrar_calificacion(input("Identificacion del estudiante: ").strip(), leer_nota())
                print("Calificacion registrada.")
            elif opcion == "7":
                curso = sistema.cursos.get(input("Codigo del curso: ").strip().upper())
                if not curso:
                    raise ValueError("Curso no encontrado")
                curso.informacion()
            elif opcion == "0":
                break
            else:
                print("Opcion no valida.")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
