UMBRAL_DESCUENTO = 5000
PORCENTAJE_DESCUENTO = 0.10
CANTIDAD_PRODUCTOS = 3


def mostrar_titulo():
    print("=== SISTEMA DE VENTAS ===")


def calcular_subtotal(precio, cantidad):
    subtotal = precio * cantidad
    return subtotal


def calcular_descuento(subtotal):
    if subtotal >= UMBRAL_DESCUENTO:
        descuento = subtotal * PORCENTAJE_DESCUENTO
    else:
        descuento = 0
    return descuento


def calcular_total(subtotal, descuento):
    total = subtotal - descuento
    return total


def mostrar_resumen(cliente, subtotal, descuento, total):
    print("\n=== RESUMEN DE LA COMPRA ===")
    print(f"Cliente: {cliente}")
    print(f"Subtotal: ${subtotal:,.2f}")
    print(f"Descuento aplicado: ${descuento:,.2f}")
    print(f"Total a pagar: ${total:,.2f}")


def main():
    mostrar_titulo()
    cliente = input("Nombre del cliente: ")

    subtotal_general = 0
    descuento_general = 0

    for numero_producto in range(1, CANTIDAD_PRODUCTOS + 1):
        print(f"\nProducto {numero_producto}")
        producto = input("Nombre del producto: ")
        precio = float(input("Precio unitario: $"))
        cantidad = int(input("Cantidad de unidades: "))

        subtotal = calcular_subtotal(precio, cantidad)
        descuento = calcular_descuento(subtotal)
        total = calcular_total(subtotal, descuento)

        print(f"Subtotal de {producto}: ${subtotal:,.2f}")
        print(f"Descuento: ${descuento:,.2f}")
        print(f"Total del producto: ${total:,.2f}")

        subtotal_general += subtotal
        descuento_general += descuento

    total_general = calcular_total(subtotal_general, descuento_general)
    mostrar_resumen(
        cliente,
        subtotal_general,
        descuento_general,
        total_general,
    )


if __name__ == "__main__":
    main()