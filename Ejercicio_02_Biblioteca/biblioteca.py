from datetime import date


class Libro:
    def __init__(self, codigo: str, titulo: str, autor: str):
        self.codigo = codigo
        self.titulo = titulo
        self.autor = autor
        self.disponible = True

    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f"{self.codigo} | {self.titulo} | {self.autor} | {estado}"


class Usuario:
    def __init__(self, identificacion: str, nombre: str):
        self.identificacion = identificacion
        self.nombre = nombre

    def __str__(self):
        return f"{self.identificacion} | {self.nombre}"


class Biblioteca:
    def __init__(self):
        self.libros = {}
        self.usuarios = {}
        self.prestamos = []

    def registrar_libro(self, libro: Libro) -> None:
        if libro.codigo in self.libros:
            raise ValueError("El codigo del libro ya existe")
        self.libros[libro.codigo] = libro

    def registrar_usuario(self, usuario: Usuario) -> None:
        if usuario.identificacion in self.usuarios:
            raise ValueError("La identificacion del usuario ya existe")
        self.usuarios[usuario.identificacion] = usuario

    def prestar(self, codigo_libro: str, id_usuario: str) -> None:
        libro = self.libros.get(codigo_libro)
        usuario = self.usuarios.get(id_usuario)
        if not libro or not usuario:
            raise ValueError("Libro o usuario no encontrado")
        if not libro.disponible:
            raise ValueError("El libro ya se encuentra prestado")
        libro.disponible = False
        self.prestamos.append({
            "libro": libro,
            "usuario": usuario,
            "fecha": date.today(),
            "activo": True,
        })

    def devolver(self, codigo_libro: str) -> None:
        for prestamo in self.prestamos:
            if prestamo["libro"].codigo == codigo_libro and prestamo["activo"]:
                prestamo["activo"] = False
                prestamo["libro"].disponible = True
                return
        raise ValueError("No existe un prestamo activo para ese libro")

    def listar_disponibles(self) -> None:
        disponibles = [l for l in self.libros.values() if l.disponible]
        if not disponibles:
            print("No hay libros disponibles.")
        for libro in disponibles:
            print(libro)

    def mostrar_prestamos_activos(self) -> None:
        activos = [p for p in self.prestamos if p["activo"]]
        if not activos:
            print("No hay prestamos activos.")
        for p in activos:
            print(
                f"{p['libro'].titulo} -> {p['usuario'].nombre} "
                f"({p['usuario'].identificacion}) | {p['fecha']}"
            )


def main():
    biblioteca = Biblioteca()
    while True:
        print("\n=== SISTEMA DE BIBLIOTECA ===")
        print("1. Registrar libro")
        print("2. Registrar usuario")
        print("3. Realizar prestamo")
        print("4. Registrar devolucion")
        print("5. Libros disponibles")
        print("6. Prestamos activos")
        print("0. Salir")
        opcion = input("Seleccione una opcion: ").strip()
        try:
            if opcion == "1":
                biblioteca.registrar_libro(Libro(
                    input("Codigo: ").strip(),
                    input("Titulo: ").strip(),
                    input("Autor: ").strip(),
                ))
                print("Libro registrado.")
            elif opcion == "2":
                biblioteca.registrar_usuario(Usuario(
                    input("Identificacion: ").strip(),
                    input("Nombre: ").strip(),
                ))
                print("Usuario registrado.")
            elif opcion == "3":
                biblioteca.prestar(
                    input("Codigo del libro: ").strip(),
                    input("Identificacion del usuario: ").strip(),
                )
                print("Prestamo realizado.")
            elif opcion == "4":
                biblioteca.devolver(input("Codigo del libro: ").strip())
                print("Devolucion registrada.")
            elif opcion == "5":
                biblioteca.listar_disponibles()
            elif opcion == "6":
                biblioteca.mostrar_prestamos_activos()
            elif opcion == "0":
                break
            else:
                print("Opcion no valida.")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
