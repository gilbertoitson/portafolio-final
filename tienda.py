inventario = {
    "G001": ("DOOM Eternal", 699.00, 5),
    "G002": ("Minecraft", 499.00, 8),
    "G003": ("The Legend of Zelda: Tears of the Kingdom", 1199.00, 3),
    "G004": ("Super Mario Wonder", 999.00, 4),
    "G005": ("Hollow knight", 249.00, 10),
}

orden = {}

print("=== TIENDA DE VIDEOJUEGOS fedelobo ===")

while True:
    print("\n1. Buscar por código")
    print("2. Agregar juego al pedido")
    print("3. Mostrar inventario")
    print("0. Terminar pedido")

    opcion = input("Selecciona una opción: ").strip()

    if opcion == "0":
        break

    if opcion == "1":
        codigo = input("Ingresa el código del videojuego: ").strip().upper()

        if codigo in inventario:
            juego, precio, stock = inventario[codigo]
            print(f"Código {codigo}: {juego} - ${precio:.2f} - Inventario: {stock}")
        else:
            print("No existe un videojuego con ese código.")

    elif opcion == "2":
        codigo = input("Código del videojuego: ").strip().upper()

        if codigo not in inventario:
            print("No existe un videojuego con ese código.")
            continue

        cantidad = input("Cantidad: ").strip()
        try:
            cantidad = int(cantidad)
            if cantidad <= 0:
                print("La cantidad debe ser mayor que cero.")
                continue
        except ValueError:
            print("Ingresa una cantidad válida.")
            continue

        juego, precio, stock = inventario[codigo]
        cantidad_actual = orden.get(codigo, 0)
        disponible = stock - cantidad_actual

        if cantidad > disponible:
            if disponible > 0:
                print(f"Solo quedan {disponible} unidades disponibles de {juego}.")
            else:
                print(f"No queda inventario disponible de {juego}.")
            continue

        orden[codigo] = cantidad_actual + cantidad
        print(f"Se agregó {juego} x {cantidad} al pedido.")

    elif opcion == "3":
        print("\n--- INVENTARIO ---")
        for codigo, (juego, precio, stock) in inventario.items():
            print(f"Código {codigo}: {juego} - ${precio:.2f} - Existencias: {stock}")

    else:
        print("Opción no válida.")

if not orden:
    print("\nNo se agregaron videojuegos al pedido.")
else:
    subtotal = sum(inventario[codigo][1] * cantidad
                   for codigo, cantidad in orden.items())
    descuento = subtotal * 0.15 if subtotal > 500 else 0
    total = subtotal - descuento

    print("\n========== RECIBO ==========")
    for codigo, cantidad in orden.items():
        juego, precio, stock = inventario[codigo]
        importe = precio * cantidad
        print(f"{juego} x {cantidad} — ${importe:.2f}")
        inventario[codigo] = (juego, precio, stock - cantidad)

    print("----------------------------")
    print(f"Subtotal:  ${subtotal:.2f}")
    print(f"Descuento: ${descuento:.2f}")
    print(f"Total:     ${total:.2f}")
    print("============================")
