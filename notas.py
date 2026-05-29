#notas

nota1 = float(input("Ingrese nota 1: "))
nota2 = float(input("Ingrese nota 2: "))
nota3 = float(input("Ingrese nota 3: "))


promedio = (nota1 + nota2 + nota3) / 3

if promedio >= 11:
    print(f"Promedio: ", promedio)
    print("El alumno está: Aprobado")

else:
    print(f"Promedio: ", promedio)
    print("El alumno está: Desaprobado")