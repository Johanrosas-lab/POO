class Plato:
    def __init__(self, codigo: str, nombre: str, precio: float):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = float(precio)

    def __str__(self):
        return f"{self.codigo} | {self.nombre} | ${self.precio:,.2f}"


class Cliente:
    def __init__(self, nombre: str):
        self.nombre = nombre


class Pedido:
    ESTADOS = {"pendiente", "preparado", "entregado"}

    def __init__(self, numero: int, cliente: Cliente):
        self.numero = numero
        self.cliente = cliente
        self.items = []
        self.estado = "pendiente"

    def agregar_plato(self, plato: Plato, cantidad: int = 1):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero")
        self.items.append((plato, cantidad))

    def calcular_total(self) -> float:
        return sum(plato.precio * cantidad for plato, cantidad in self.items)

    def cambiar_estado(self, nuevo_estado: str):
        nuevo_estado = nuevo_estado.lower()
        if nuevo_estado not in self.ESTADOS:
            raise ValueError("Estado no permitido")
        self.estado = nuevo_estado

    def resumen(self) -> str:
        return (
            f"Pedido #{self.numero} | Cliente: {self.cliente.nombre} | "
            f"Estado: {self.estado.capitalize()} | Total: ${self.calcular_total():,.2f}"
        )


class Restaurante:
    def __init__(self):
        self.menu = {}
        self.pedidos = {}
        self._consecutivo = 1

    def agregar_plato_menu(self, plato: Plato):
        self.menu[plato.codigo] = plato

    def consultar_menu(self):
        for plato in self.menu.values():
            print(plato)

    def crear_pedido(self, cliente: Cliente) -> Pedido:
        pedido = Pedido(self._consecutivo, cliente)
        self.pedidos[self._consecutivo] = pedido
        self._consecutivo += 1
        return pedido


def main():
    restaurante = Restaurante()
    restaurante.agregar_plato_menu(Plato("P01", "Hamburguesa especial", 28000))
    restaurante.agregar_plato_menu(Plato("P02", "Pasta carbonara", 32000))
    restaurante.agregar_plato_menu(Plato("P03", "Ensalada de la casa", 22000))
    restaurante.agregar_plato_menu(Plato("B01", "Limonada natural", 9000))

    pedido_actual = None
    while True:
        print("\n=== SISTEMA DE RESTAURANTE ===")
        print("1. Consultar menu")
        print("2. Crear pedido")
        print("3. Agregar plato al pedido actual")
        print("4. Ver total del pedido actual")
        print("5. Cambiar estado del pedido")
        print("6. Mostrar pedidos")
        print("0. Salir")
        opcion = input("Seleccione una opcion: ").strip()
        try:
            if opcion == "1":
                restaurante.consultar_menu()
            elif opcion == "2":
                pedido_actual = restaurante.crear_pedido(Cliente(input("Nombre del cliente: ").strip()))
                print(f"Pedido #{pedido_actual.numero} creado.")
            elif opcion == "3":
                if not pedido_actual:
                    print("Primero cree un pedido.")
                    continue
                restaurante.consultar_menu()
                plato = restaurante.menu.get(input("Codigo del plato: ").strip().upper())
                if not plato:
                    print("Plato no encontrado.")
                    continue
                pedido_actual.agregar_plato(plato, int(input("Cantidad: ")))
                print("Plato agregado.")
            elif opcion == "4":
                if pedido_actual:
                    print(pedido_actual.resumen())
                else:
                    print("No hay pedido actual.")
            elif opcion == "5":
                if not pedido_actual:
                    print("No hay pedido actual.")
                    continue
                pedido_actual.cambiar_estado(input("Estado (pendiente/preparado/entregado): ").strip())
                print("Estado actualizado.")
            elif opcion == "6":
                if not restaurante.pedidos:
                    print("No hay pedidos registrados.")
                for pedido in restaurante.pedidos.values():
                    print(pedido.resumen())
            elif opcion == "0":
                break
            else:
                print("Opcion no valida.")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
