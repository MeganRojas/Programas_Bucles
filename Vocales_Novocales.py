#Vocales y no vocales
while True:
    letra = input("Ingrese una letra (espacio termina): ")
    if letra == " ":
        break
    letra = letra.lower()
    if letra in "aeiou":
        print("vocal")
    else:
        print("Consonante")
print("Programa finalizado.")