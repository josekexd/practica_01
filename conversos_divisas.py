soles = float(input("Ingresa la cantidad en Soles (PEN): "))

dolares = soles / 3.75
euros = soles / 4.05

print(f"{soles} Soles son: {round(dolares, 2)} Dólares (USD)")
print(f"{soles} Soles son: {round(euros, 2)} Euros (EUR)")