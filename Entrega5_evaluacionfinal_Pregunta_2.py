"""
Sistema de gestión de precios con promociones para un restaurante.
Permite visualizar, agregar productos y aplicar un descuento condicional.
"""

from typing import List, Union

# ----------------------------------------------------------------------
# Constantes de configuración inicial
# ----------------------------------------------------------------------
DESCUENTO: float = 0.15           # 15 %
CATEGORIA_OBJETIVO: str = "Plato fuerte"
UMBRAL_PRECIO: float = 20.00

# ----------------------------------------------------------------------
# Matriz inicial con 6 productos de categorías variadas
# ----------------------------------------------------------------------
menu: List[List[Union[str, float]]] = [
    ["Ensalada César",        "Entrada",       12.50],
    ["Sopa de cebolla",       "Entrada",        8.00],
    ["Filete de res",         "Plato fuerte",  25.00],
    ["Pasta Alfredo",         "Plato fuerte",  15.00],
    ["Salmón a la plancha",   "Plato fuerte",  22.00],
    ["Tiramisú",              "Postre",         9.00],
]

# ----------------------------------------------------------------------
# Módulo de negocio: cálculo del precio final
# ----------------------------------------------------------------------
def calcular_precio_final(producto: List[Union[str, float]]) -> float:
    """
    Calcula el precio final de un producto aplicando un descuento del
    porcentaje definido si la categoría coincide con la categoría objetivo
    y el precio base supera el umbral configurado.

    Args:
        producto: [nombre, categoría, precio_base].

    Returns:
        Precio final con dos decimales.
    """
    _, categoria, precio_base = producto
    precio_base = float(precio_base)

    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        return round(precio_base * (1 - DESCUENTO), 2)
    return round(precio_base, 2)

# ----------------------------------------------------------------------
# Funciones auxiliares para el menú de usuario
# ----------------------------------------------------------------------
def mostrar_productos() -> None:
    """Muestra la tabla completa de productos con precios base y final."""
    print("\n" + "=" * 75)
    print(f"Promoción: {DESCUENTO*100:.0f}% de descuento en "
          f"'{CATEGORIA_OBJETIVO}' con precio > ${UMBRAL_PRECIO:.2f}")
    print("=" * 75)
    print(f"{'#':<3} {'Producto':<25} {'Categoría':<15} {'Precio Base':>12} {'Precio Final':>15}")
    print("-" * 75)

    for i, producto in enumerate(menu, start=1):
        nombre, categoria, precio_base = producto
        precio_final = calcular_precio_final(producto)
        print(f"{i:<3} {nombre:<25} {categoria:<15} ${precio_base:>11.2f} ${precio_final:>11.2f}")

    # Pequeño resumen
    total_base = sum(float(p[2]) for p in menu)
    total_final = sum(calcular_precio_final(p) for p in menu)
    print("-" * 75)
    print(f"    {'TOTAL':<43} ${total_base:>11.2f} ${total_final:>11.2f}")

def agregar_producto() -> None:
    """Permite ingresar un nuevo producto al menú."""
    print("\n--- Agregar nuevo producto ---")
    nombre = input("Nombre: ").strip()
    while not nombre:
        nombre = input("Nombre no puede estar vacío. Ingrese nombre: ").strip()

    categoria = input("Categoría: ").strip()
    while not categoria:
        categoria = input("Categoría no puede estar vacía. Ingrese categoría: ").strip()

    while True:
        try:
            precio = float(input("Precio base ($): ").strip())
            if precio <= 0:
                print("El precio debe ser positivo.")
                continue
            break
        except ValueError:
            print("Debe ingresar un número válido (ej: 10.50).")

    menu.append([nombre, categoria, precio])
    print(f"Producto '{nombre}' agregado correctamente.")

def configurar_promocion() -> None:
    """Permite modificar los parámetros de la promoción."""
    global DESCUENTO, CATEGORIA_OBJETIVO, UMBRAL_PRECIO

    print("\n--- Configurar promoción (ENTER para mantener valor actual) ---")

    nuevo_desc = input(f"Porcentaje de descuento actual ({DESCUENTO*100:.0f}%): ").strip()
    if nuevo_desc:
        try:
            val = float(nuevo_desc)
            if 0 <= val <= 100:
                DESCUENTO = val / 100
            else:
                print("Valor fuera de rango (0-100). Se mantiene el actual.")
        except ValueError:
            print("Entrada no válida. Se mantiene el actual.")

    nueva_cat = input(f"Categoría objetivo actual ('{CATEGORIA_OBJETIVO}'): ").strip()
    if nueva_cat:
        CATEGORIA_OBJETIVO = nueva_cat

    nuevo_umbral = input(f"Umbral de precio actual (${UMBRAL_PRECIO:.2f}): ").strip()
    if nuevo_umbral:
        try:
            val = float(nuevo_umbral)
            if val >= 0:
                UMBRAL_PRECIO = val
            else:
                print("El umbral no puede ser negativo. Se mantiene el actual.")
        except ValueError:
            print("Entrada no válida. Se mantiene el actual.")

    print("Nueva configuración guardada.")
    print(f"  Descuento: {DESCUENTO*100:.0f}% | Categoría: {CATEGORIA_OBJETIVO} | Umbral: ${UMBRAL_PRECIO:.2f}")

# ----------------------------------------------------------------------
# Bloque principal: menú interactivo
# ----------------------------------------------------------------------
if __name__ == "__main__":
    while True:
        print("\n" + "=" * 40)
        print(" MENÚ PRINCIPAL - GESTIÓN DE PRECIOS ")
        print("=" * 40)
        print("1. Mostrar todos los productos y precios finales")
        print("2. Agregar un nuevo producto")
        print("3. Cambiar parámetros de la promoción")
        print("4. Salir")
        opcion = input("Seleccione una opción (1-4): ").strip()

        if opcion == "1":
            mostrar_productos()
        elif opcion == "2":
            agregar_producto()
        elif opcion == "3":
            configurar_promocion()
        elif opcion == "4":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida. Intente de nuevo.")