# Parcial de Programación Orientada a Objetos en Python

Repositorio académico con diez aplicaciones de consola desarrolladas para practicar Programación Orientada a Objetos (POO) en Python. Cada ejercicio resuelve un caso independiente mediante clases, objetos, atributos, métodos, constructores, encapsulamiento, herencia, relaciones entre clases y colecciones.

**Autor:** Johan Rosas  
**Lenguaje:** Python 3  
**Tipo de proyecto:** Aplicaciones de consola  
**Dependencias externas:** Ninguna

## Objetivo

Desarrollar habilidades en Programación Orientada a Objetos en Python mediante soluciones pequeñas, funcionales y separadas por ejercicio. El repositorio prioriza código legible, validaciones básicas y una estructura que permita ejecutar cada programa directamente desde consola.

## Estructura del repositorio

```text
POO_Python_Parcial/
|-- README.md
|-- .gitignore
|-- Ejercicio_01_Estudiantes/
|   `-- estudiantes.py
|-- Ejercicio_02_Biblioteca/
|   `-- biblioteca.py
|-- Ejercicio_03_Cuenta_Bancaria/
|   `-- cuenta_bancaria.py
|-- Ejercicio_04_Inventario/
|   `-- inventario.py
|-- Ejercicio_05_Vehiculos/
|   `-- vehiculos.py
|-- Ejercicio_06_Reservas_Hotel/
|   `-- reservas_hotel.py
|-- Ejercicio_07_Ventas/
|   `-- ventas.py
|-- Ejercicio_08_Empleados/
|   `-- empleados.py
|-- Ejercicio_09_Restaurante/
|   `-- restaurante.py
`-- Ejercicio_10_Cursos/
    `-- cursos.py
```

## Ejercicios desarrollados

| # | Ejercicio | Clases principales | Conceptos aplicados |
|---|-----------|--------------------|---------------------|
| 1 | Gestión de estudiantes | `Estudiante`, `GestorEstudiantes` | Encapsulamiento, colecciones, promedio y estado académico |
| 2 | Biblioteca | `Libro`, `Usuario`, `Biblioteca` | Relaciones entre objetos, préstamos y devoluciones |
| 3 | Cuenta bancaria | `CuentaBancaria` | Encapsulamiento, validaciones y registro de movimientos |
| 4 | Inventario | `Producto`, `Inventario` | Composición, búsqueda, actualización y cálculos |
| 5 | Vehículos | `Vehiculo`, `Carro`, `Motocicleta` | Herencia, clase abstracta y polimorfismo |
| 6 | Reservas de hotel | `Habitacion`, `Cliente`, `Reserva`, `Hotel` | Asociación de clases, fechas y disponibilidad |
| 7 | Ventas | `Producto`, `Cliente`, `Venta`, `DetalleVenta` | Composición, subtotales, IVA y factura |
| 8 | Empleados | `Empleado`, `EmpleadoFijo`, `EmpleadoPorHoras` | Herencia, polimorfismo y cálculo de salario |
| 9 | Restaurante | `Plato`, `Cliente`, `Pedido`, `Restaurante` | Relaciones, colecciones y estados de pedido |
| 10 | Cursos | `Curso`, `Profesor`, `Estudiante`, `SistemaCursos` | Relaciones entre clases, matrículas y calificaciones |

## Requisitos

- Python 3.10 o superior recomendado.
- Terminal, consola o IDE con soporte para Python.
- No se requieren paquetes de terceros.

Verificar la versión instalada:

```bash
python3 --version
```

## Ejecución

Clone el repositorio y entre a la carpeta del proyecto:

```bash
git clone <URL_DEL_REPOSITORIO>
cd POO_Python_Parcial
```

Cada ejercicio se ejecuta de forma independiente. Ejemplos:

```bash
python3 Ejercicio_01_Estudiantes/estudiantes.py
python3 Ejercicio_05_Vehiculos/vehiculos.py
python3 Ejercicio_10_Cursos/cursos.py
```

También puede ingresar a una carpeta y ejecutar directamente su archivo:

```bash
cd Ejercicio_02_Biblioteca
python3 biblioteca.py
```

## Criterios de implementación

Las soluciones siguen una misma línea de trabajo:

- Cada entidad importante se representa mediante una clase.
- Los constructores inicializan el estado de los objetos.
- Los métodos concentran las operaciones del negocio.
- Se utilizan colecciones para administrar múltiples registros.
- Se aplican validaciones para evitar operaciones inválidas.
- Los ejercicios de vehículos y empleados utilizan herencia y polimorfismo.
- Los atributos que requieren mayor control se manejan mediante encapsulamiento.
- Todos los programas ofrecen interacción desde consola.

## Resumen funcional

### 01. Estudiantes
Registra estudiantes y notas, calcula el promedio individual y determina si el estudiante aprueba con promedio mayor o igual a 3.0.

### 02. Biblioteca
Administra libros y usuarios, permite préstamos y devoluciones, lista libros disponibles y muestra préstamos activos.

### 03. Cuenta bancaria
Permite consignar, retirar, consultar saldo y revisar movimientos. Un retiro nunca puede superar el saldo disponible.

### 04. Inventario
Administra productos por código, permite modificar cantidades, realizar búsquedas y calcular el valor monetario total del inventario.

### 05. Vehículos
Implementa una clase base abstracta `Vehiculo` y las clases derivadas `Carro` y `Motocicleta`, demostrando herencia y polimorfismo.

### 06. Reservas de hotel
Registra clientes, consulta habitaciones disponibles, crea y cancela reservas y calcula el costo de la estadía según el número de noches.

### 07. Ventas
Construye una venta a partir de productos seleccionados, genera detalles, calcula subtotal, IVA del 19 % y total, y presenta una factura en consola.

### 08. Empleados
Gestiona empleados fijos y por horas. Cada tipo calcula su salario mediante su propia implementación del método `calcular_salario()`.

### 09. Restaurante
Administra un menú y pedidos, permite agregar platos, calcular el total y cambiar el estado entre `pendiente`, `preparado` y `entregado`.

### 10. Cursos
Permite crear cursos, registrar profesores y estudiantes, asignar docentes, matricular estudiantes, registrar calificaciones y consultar promedios.

## Validación del proyecto

Todos los archivos pueden verificarse sintácticamente desde la raíz con:

```bash
python3 -m compileall .
```

El proyecto fue diseñado para ejecutarse sin configuraciones adicionales ni archivos externos.

## Nota académica

Este repositorio contiene implementaciones independientes para evidenciar los fundamentos de POO. La prioridad es que cada ejercicio sea fácil de revisar, ejecutar y explicar durante una sustentación técnica.
