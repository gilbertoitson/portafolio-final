calificaciones = []


def agregar_calificacion():
    nombre = input("Nombre del alumno: ").strip()
    if not nombre:
        print("El nombre no puede estar vacio.")
        return

    try:
        calificacion = float(input("Calificacion: "))
    except ValueError:
        print("Ingresa una calificacion numerica.")
        return

    calificaciones.append((nombre, calificacion))
    print("Calificacion agregada.")


def ver_calificaciones():
    if not calificaciones:
        print("No hay calificaciones registradas.")
        return

    print("\nLista de calificaciones:")
    for nombre, calificacion in calificaciones:
        print(f"{nombre}: {calificacion:g}")


def buscar_alumno():
    nombre_buscado = input("Nombre del alumno que deseas buscar: ").strip()
    resultados = [
        (nombre, calificacion)
        for nombre, calificacion in calificaciones
        if nombre.casefold() == nombre_buscado.casefold()
    ]

    if resultados:
        for nombre, calificacion in resultados:
            print(f"{nombre}: {calificacion:g}")
    else:
        print("No se encontro ese alumno.")


def main():
    while True:
        print("\nMenu")
        print("1. Agregar calificaciones")
        print("2. Ver lista de calificaciones")
        print("3. Buscar alumno por nombre")
        print("4. Salir")

        opcion = input("Elige una opcion: ").strip()

        if opcion == "1":
            agregar_calificacion()
        elif opcion == "2":
            ver_calificaciones()
        elif opcion == "3":
            buscar_alumno()
        elif opcion == "4":
            print("Hasta luego.")
            break
        else:
            print("Opcion no valida. Elige un numero del 1 al 4.")


if __name__ == "__main__":
    main()