#Calculadora basica 
while True:
    print("1.suma 2.resta 3.multiplicacion 4.division 5.salir")
    op = int(input("Ingrese una opcion: "))
    if op == 5:
        break
    a = float(input("Primer numero: "))
    b = float(input("Segundo numero: "))
    match op:
        case 1: print("Suma:", a + b)
        case 2: print("Resta:", a - b)
        case 3: print("Multiplicacion:", a * b)
        case 4: 
            if b != 0:
                print(a / b)
            else:
                print("Error: Division por cero")
    resp = input("Desea continuar? (s/n): ").lower()
    if resp == "n":
        break
