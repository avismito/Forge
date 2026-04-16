print("1 - Básico: Números enteros del 0 al 100")
for i in range(101):
    print(i, end=", ")

print("\n")
print("2 - Múltiplos de 2: Números múltiplos de 2 entre 2 y 500")
for i in range(2,501):
    if i%2 == 0:
        print(i, end=", ")

print("\n")
print("3 - Contando Vanilla Ice: Números enteros del 1 al 100, si es div por 5 = 'ice ice', si es div por 10 = 'baby'")
for i in range(1,101):
    if i%10 == 0:
        print('baby')
    elif i%5 == 0:
        print('ice ice')
    else:
        print(i, end=", ")

print("\n")
print("4 - Wow. Número gigante a la vista: Suma total de los números pares del 0 al 500.000")
suma = 0
for i in range(500000):
    if i%2 == 0:
        suma += i
print(suma)

print("\n")
print("5 - Regrésame al 3: Números positivos desde 2024 hacia abajo, de 3 en 3")
for i in range (2024,0,-3):
    print(i,end=", ")

print("\n")
print("6 - Contador dinámico: Tres variables, imprimir múltiplos entre 2 números")
numInicial = 3
numFinal = 10
multiplo = 2
for i in range(numInicial,numFinal+1):
    if i%multiplo == 0:
        print(i, end=", ")