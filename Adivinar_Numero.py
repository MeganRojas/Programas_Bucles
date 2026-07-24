#Programa para adivinar un numero random
import random
secreto = random.randint(1, 100)
while True:
    intento = int(input("Adivina el numero entre 1 y 100: "))
    if intento < secreto:
        print("El numero es demasiado bajo")
    elif intento > secreto:
        print("El numero es demasiado alto")
    else:
        print("Correcto! El numero secreto era:", secreto)
        break
print("El juego ha terminado, el numero secreto era:", secreto)

