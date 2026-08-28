from datetime import datetime


class Habitacion:
    def __init__(self, numero: int, tipo: str, precio_noche: float):
        self.numero = numero
        self.tipo = tipo
        self.precio_noche = float(precio_noche)
        self.disponible = True

    def __str__(self):
        estado = "Disponible" if self.disponible else "Reservada"
        return f"Habitacion {self.numero} | {self.tipo} | ${self.precio_noche:,.2f}/noche | {estado}"


class Cliente:
    def __init__(self, identificacion: str, nombre: str):
        self.identificacion = identificacion
        self.nombre = nombre


class Reserva:
    def __init__(self, codigo: int, cliente: Cliente, habitacion: Habitacion,
                 fecha_entrada: datetime, fecha_salida: datetime):
        if fecha_salida <= fecha_entrada:
            raise ValueError("La fecha de salida debe ser posterior a la de entrada")
        self.codigo = codigo
        self.cliente = cliente
        self.habitacion = habitacion
        self.fecha_entrada = fecha_entrada
        self.fecha_salida = fecha_salida
        self.activa = True

    @property
    def noches(self) -> int:
        return (self.fecha_salida - self.fecha_entrada).days

    def calcular_costo(self) -> float:
        return self.noches * self.habitacion.precio_noche

    def __str__(self):
        estado = "Activa" if self.activa else "Cancelada"
        return (
            f"Reserva {self.codigo} | {self.cliente.nombre} | Hab. {self.habitacion.numero} | "
            f"{self.noches} noche(s) | Total: ${self.calcular_costo():,.2f} | {estado}"
        )


class Hotel:
    def __init__(self):
        self.habitaciones = {}
        self.clientes = {}
        self.reservas = {}
        self._consecutivo = 1

    def agregar_habitacion(self, habitacion: Habitacion):
        self.habitaciones[habitacion.numero] = habitacion

    def registrar_cliente(self, cliente: Cliente):
        if cliente.identificacion in self.clientes:
            raise ValueError("El cliente ya existe")
        self.clientes[cliente.identificacion] = cliente

    def habitaciones_disponibles(self):
        return [h for h in self.habitaciones.values() if h.disponible]

    def realizar_reserva(self, id_cliente: str, numero_habitacion: int,
                         entrada: datetime, salida: datetime) -> Reserva:
        cliente = self.clientes.get(id_cliente)
        habitacion = self.habitaciones.get(numero_habitacion)
        if not cliente or not habitacion:
            raise ValueError("Cliente o habitacion no encontrado")
        if not habitacion.disponible:
            raise ValueError("La habitacion no esta disponible")
        reserva = Reserva(self._consecutivo, cliente, habitacion, entrada, salida)
        self.reservas[self._consecutivo] = reserva
        self._consecutivo += 1
        habitacion.disponible = False
        return reserva

    def cancelar_reserva(self, codigo: int):
        reserva = self.reservas.get(codigo)
        if not reserva or not reserva.activa:
            raise ValueError("Reserva activa no encontrada")
        reserva.activa = False
        reserva.habitacion.disponible = True


def leer_fecha(mensaje):
    try:
        return datetime.strptime(input(mensaje), "%Y-%m-%d")
    except ValueError:
        raise ValueError("Use el formato AAAA-MM-DD")


def main():
    hotel = Hotel()
    hotel.agregar_habitacion(Habitacion(101, "Sencilla", 120000))
    hotel.agregar_habitacion(Habitacion(102, "Doble", 180000))
    hotel.agregar_habitacion(Habitacion(201, "Suite", 320000))

    while True:
        print("\n=== SISTEMA DE RESERVAS DE HOTEL ===")
        print("1. Registrar cliente")
        print("2. Consultar habitaciones disponibles")
        print("3. Realizar reserva")
        print("4. Cancelar reserva")
        print("5. Mostrar reservas")
        print("0. Salir")
        opcion = input("Seleccione una opcion: ").strip()
        try:
            if opcion == "1":
                hotel.registrar_cliente(Cliente(
                    input("Identificacion: ").strip(), input("Nombre: ").strip()
                ))
                print("Cliente registrado.")
            elif opcion == "2":
                disponibles = hotel.habitaciones_disponibles()
                for h in disponibles:
                    print(h)
                if not disponibles:
                    print("No hay habitaciones disponibles.")
            elif opcion == "3":
                id_cliente = input("Identificacion del cliente: ").strip()
                numero = int(input("Numero de habitacion: "))
                entrada = leer_fecha("Fecha entrada (AAAA-MM-DD): ")
                salida = leer_fecha("Fecha salida (AAAA-MM-DD): ")
                reserva = hotel.realizar_reserva(id_cliente, numero, entrada, salida)
                print(f"Reserva creada. Costo: ${reserva.calcular_costo():,.2f}")
            elif opcion == "4":
                hotel.cancelar_reserva(int(input("Codigo de reserva: ")))
                print("Reserva cancelada.")
            elif opcion == "5":
                if not hotel.reservas:
                    print("No hay reservas registradas.")
                for reserva in hotel.reservas.values():
                    print(reserva)
            elif opcion == "0":
                break
            else:
                print("Opcion no valida.")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
