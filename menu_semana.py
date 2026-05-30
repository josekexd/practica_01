opcion = int(input("Ingresa un número del 1 al 7 para saber el día: "))

print("--- Día de la semana ---")

match opcion:
    case 1:
        print("Lunes")
    case 2:
        print("Martes")
    case 3:
        print("Miércoles")
    case 4:
        print("Jueves")
    case 5:
        print("Viernes")
    case 6:
        print("Sábado")
    case 7:
        print("Domingo")
    case _:
        print("Error: El número debe estar entre 1 y 7.")