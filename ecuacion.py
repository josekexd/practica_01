a = float(input("Ingresa a: "))
b = float(input("Ingresa b: "))
c = float(input("Ingresa c: "))

disc = b**2 - 4*a*c

print("\n--- Resultado ---")

if disc > 0:
    x1 = (-b + disc**0.5) / (2*a)
    x2 = (-b - disc**0.5) / (2*a)
    print(f"Dos raíces reales: x1 = {round(x1, 2)} y x2 = {round(x2, 2)}")

elif disc == 0:
    x = -b / (2*a)
    print(f"Una raíz doble: x = {round(x, 2)}")

else:
    parte_real = -b / (2*a)
    parte_imag = (-disc)**0.5 / (2*a)
    print(f"Raíces complejas:")
    print(f"x1 = {round(parte_real, 2)} + {round(parte_imag, 2)}i")
    print(f"x2 = {round(parte_real, 2)} - {round(parte_imag, 2)}i")