class Producto:
    def __init__(self, codigo: str, nombre: str, precio: float):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = float(precio)

    def __str__(self):
        return f"{self.codigo} | {self.nombre} | ${self.precio:,.2f}"


class Cliente:
    def __init__(self, identificacion: str, nombre: str):
        self.identificacion = identificacion
        self.nombre = nombre


class DetalleVenta:
    def __init__(self, producto: Producto, cantidad: int):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero")
        self.producto = producto
        self.cantidad = cantidad

    def subtotal(self) -> float:
        return self.producto.precio * self.cantidad


class Venta:
    IVA = 0.19

    def __init__(self, cliente: Cliente):
        self.cliente = cliente
        self.detalles = []

    def agregar_producto(self, producto: Producto, cantidad: int):
        self.detalles.append(DetalleVenta(producto, cantidad))

    def subtotal(self) -> float:
        return sum(d.subtotal() for d in self.detalles)

    def impuestos(self) -> float:
        return self.subtotal() * self.IVA

    def total(self) -> float:
        return self.subtotal() + self.impuestos()

    def mostrar_factura(self):
        print("\n" + "=" * 58)
        print("FACTURA DE VENTA")
        print(f"Cliente: {self.cliente.nombre} - {self.cliente.identificacion}")
        print("-" * 58)
        print(f"{'Producto':25} {'Cant.':>5} {'V.Unit':>12} {'Subtotal':>12}")
        for d in self.detalles:
            print(
                f"{d.producto.nombre[:25]:25} {d.cantidad:>5} "
                f"{d.producto.precio:>12,.2f} {d.subtotal():>12,.2f}"
            )
        print("-" * 58)
        print(f"Subtotal: ${self.subtotal():,.2f}")
        print(f"IVA (19%): ${self.impuestos():,.2f}")
        print(f"TOTAL: ${self.total():,.2f}")
        print("=" * 58)


def main():
    catalogo = {
        "P01": Producto("P01", "Teclado mecanico", 180000),
        "P02": Producto("P02", "Mouse inalambrico", 85000),
        "P03": Producto("P03", "Monitor 24 pulgadas", 720000),
        "P04": Producto("P04", "Memoria USB 64 GB", 45000),
    }

    print("=== SISTEMA DE VENTAS ===")
    cliente = Cliente(input("Identificacion del cliente: ").strip(), input("Nombre: ").strip())
    venta = Venta(cliente)

    while True:
        print("\nCatalogo:")
        for producto in catalogo.values():
            print(producto)
        codigo = input("Codigo del producto (FIN para terminar): ").strip().upper()
        if codigo == "FIN":
            break
        producto = catalogo.get(codigo)
        if not producto:
            print("Producto no encontrado.")
            continue
        try:
            cantidad = int(input("Cantidad: "))
            venta.agregar_producto(producto, cantidad)
            print("Producto agregado a la venta.")
        except ValueError as error:
            print(f"Error: {error}")

    if venta.detalles:
        venta.mostrar_factura()
    else:
        print("No se registraron productos en la venta.")


if __name__ == "__main__":
    main()
