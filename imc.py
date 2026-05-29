#imc

peso = float(input("Ingrese su peso: "))
talla = float(input("Ingrese su talla: "))


imc = peso / (talla * 2)

print("IMC:", imc)


if imc < 18.5:
    print("Bajo peso")
elif imc < 24.9:
    print("Normal")
elif imc < 29.9:
    print("Sobrepeso")
elif imc < 34.9:
    print("Obesidad I")
elif imc < 39.9:
    print("Obesidad II")
else:
    print("Obesidad III")