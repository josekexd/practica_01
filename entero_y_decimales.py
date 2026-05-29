#entero y decimales

numero = float(input("Ingrese un número: "))

if numero > 0:
    print("El número es positivo")

elif numero < 0:
    print("El número es negativo")

else:
    print("El número es cero")

if numero % 1 == 0:
    print("El número es entero")
    
else:
    print("El número es decimal")