import math
radio = float(input("Ingresa el radio del círculo: "))

perimetro = 2 * math.pi * radio
area = math.pi * (radio ** 2) 

print("-- Resultados del Círculo --")
print(f"Radio ingresado: {radio}")
print(f"Perímetro (Circunferencia): {round(perimetro, 2)}")
print(f"Área: {round(area, 2)}")