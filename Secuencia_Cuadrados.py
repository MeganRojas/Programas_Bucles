#Secuencia de cuadrados
N = int(input("Ingrese un numero positivo: "))
i = 1
while True:
    print(i**2, end=" ")
    i += 1
    if i > N:
        break
print("Secuencia de cuadrados hasta: ",N)