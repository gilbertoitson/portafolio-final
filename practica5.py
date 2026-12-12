menu = {
    1: ("Hamburguesa", 150.00),
    2: ("Pizza", 220.00),
    3: ("Ensalada", 95.00),
    4: ("Papas fritas", 65.00),
    5: ("Refresco", 35.00),
}

orden = {}

print("=== MENÚ DEL RESTAURANTE fedelobo ===")
for numero, (producto, precio) in menu.items():
    print(f"{numero}. {producto}: ${precio:.2f}")
print("0. Terminar pedido")

while True:
    try:
        seleccion = int(input("\nSelecciona un producto: "))
    except ValueError:
        print("Ingresa un número válido.")
        continue

    if seleccion == 0:
        break
    if seleccion not in menu:
        print("Esa opción no está en el menú.")
        continue

    try:
        cantidad = int(input("Cantidad: "))
        if cantidad <= 0:
            print("La cantidad debe ser mayor que cero.")
            continue
    except ValueError:
        print("Ingresa una cantidad válida.")
        continue

    orden[seleccion] = orden.get(seleccion, 0) + cantidad

if not orden:
    print("\nNo se agregaron productos a la orden.")
else:
    subtotal = sum(menu[numero][1] * cantidad for numero, cantidad in orden.items())
    descuento = subtotal * 0.15 if subtotal > 500 else 0
    total = subtotal - descuento

    print("\n========== RECIBO ==========")
    for numero, cantidad in orden.items():
        producto, precio = menu[numero]
        importe = precio * cantidad
        print(f"{producto} x {cantidad} — ${importe:.2f}")

    print("----------------------------")
    print(f"Subtotal:  ${subtotal:.2f}")
    print(f"Descuento: ${descuento:.2f}")
    print(f"Total:     ${total:.2f}")
    print("============================")