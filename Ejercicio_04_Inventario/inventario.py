class Producto:
    def __init__(self, codigo: str, nombre: str, precio: float, cantidad: int):
        if precio < 0 or cantidad < 0:
            raise ValueError("Precio y cantidad no pueden ser negativos")
        self.codigo = codigo
        self.nombre = nombre
        self.precio = float(precio)
        self.cantidad = int(cantidad)

    def valor_stock(self) -> float:
        return self.precio * self.cantidad

    def __str__(self):
        return (
            f"{self.codigo} | {self.nombre} | Precio: ${self.precio:,.2f} | "
            f"Cantidad: {self.cantidad} | Stock: ${self.valor_stock():,.2f}"
        )


class Inventario:
    def __init__(self):
        self.productos = {}

    def agregar_producto(self, producto: Producto) -> None:
        if producto.codigo in self.productos:
            raise ValueError("Ya existe un producto con ese codigo")
        self.productos[producto.codigo] = producto

    def modificar_cantidad(self, codigo: str, nueva_cantidad: int) -> None:
        if nueva_cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa")
        producto = self.buscar_producto(codigo)
        if not producto:
            raise ValueError("Producto no encontrado")
        producto.cantidad = nueva_cantidad

    def buscar_producto(self, codigo: str):
        return self.productos.get(codigo)

    def calcular_valor_total(self) -> float:
        return sum(p.valor_stock() for p in self.productos.values())

    def listar(self) -> None:
        if not self.productos:
            print("Inventario vacio.")
            return
        for producto in self.productos.values():
            print(producto)


def leer_float(mensaje):
    try:
        return float(input(mensaje))
    except ValueError:
        raise ValueError("Debe ingresar un numero valido")


def leer_int(mensaje):
    try:
        return int(input(mensaje))
    except ValueError:
        raise ValueError("Debe ingresar un numero entero")


def main():
    inventario = Inventario()
    while True:
        print("\n=== SISTEMA DE INVENTARIO ===")
        print("1. Agregar producto")
        print("2. Modificar cantidad")
        print("3. Buscar producto")
        print("4. Listar inventario")
        print("5. Valor total del inventario")
        print("0. Salir")
        opcion = input("Seleccione una opcion: ").strip()
        try:
            if opcion == "1":
                producto = Producto(
                    input("Codigo: ").strip(),
                    input("Nombre: ").strip(),
                    leer_float("Precio: "),
                    leer_int("Cantidad: "),
                )
                inventario.agregar_producto(producto)
                print("Producto agregado.")
            elif opcion == "2":
                inventario.modificar_cantidad(
                    input("Codigo: ").strip(), leer_int("Nueva cantidad: ")
                )
                print("Cantidad actualizada.")
            elif opcion == "3":
                producto = inventario.buscar_producto(input("Codigo: ").strip())
                print(producto if producto else "Producto no encontrado.")
            elif opcion == "4":
                inventario.listar()
            elif opcion == "5":
                print(f"Valor total: ${inventario.calcular_valor_total():,.2f}")
            elif opcion == "0":
                break
            else:
                print("Opcion no valida.")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
