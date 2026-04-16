numero1 = 70 # declaración de variable, inicializar entero (int)
numero2 = 3.14 # declaración de variable, inicializar flotante (float)
booleano = False # declaración de variable, inicializar booleano (bool)
cadena = 'Hola Mundo' # declaración de variable, inicializar cadena (str)
ingredientes_pastel = ['Harina', 'Leche', 'Huevos', 'Vainilla', 'Chocolate'] # declaración de variable, inicialización lista
persona = {'nombre': 'Patricio', 'pais': 'México', 'edad': 35, 'soltero': False} # declaración de variable, inicialización diccionario
frutas = ('guayaba', 'fresa', 'papaya') # declaración de variable, inicialización tupla
print(type(frutas)) # revisión de tipo (tupla)
print(ingredientes_pastel[2]) # accesar valor = 'Huevos' (lista)
ingredientes_pastel.append('Mantequilla') # agregar valor (lista)
print(persona['nombre']) # accesar valor = 'Patricio' (diccionario)
persona['nombre'] = 'Kevin' # cambiar valor = 'Patricio' -> 'Kevin' (diccionario)
persona['color_ojos'] = 'cafe' # agregar valor = 'color_ojos' : 'cafe' (diccionario)
print(frutas[2]) # accesar valor = 'papaya' (tupla)

if numero1 > 45: # condicional if
    print("Numero mayor")
else: # condicional else
    print("Numero menor")

if len(cadena) < 5: # condicional if
    print("Cadena corta")
elif len(cadena) > 15: # condicional else if
    print("Cadena larga")
else: # condicional else
    print("Cadena perfecta")

for x in range(8): # inicio bucle for
    print(x) # fin bucle for
for x in range(2,8): # inicio bucle for
    print(x) # fin bucle for
for x in range(2,8,2): # inicio bucle for
    print(x) # fin bucle for
x = 0 # declaración de variable, cambiar valor
while(x < 8): # inicio bucle while
    print(x) # función
    x += 1 # incremento bucle while

ingredientes_pastel.pop()
ingredientes_pastel.pop(1)

print(persona)
persona.pop('color_ojos')
print(persona)

for ingrediente in ingredientes_pastel:
    if ingrediente == 'Harina':
        continue
    print('Después de la primera sentencia')
    if ingrediente == 'Chocolate':
        break

def imprime_hola_10_veces():
    for numero in range(10):
        print('Hola')

imprime_hola_10_veces()

def imprime_hola_n_veces(n):
    for numero in range(n):
        print('Hola')

imprime_hola_n_veces(5)

def imprime_hola_n_o_diez_veces(n = 10):
    for numero in range(n):
        print('Hola')

imprime_hola_n_o_diez_veces()
imprime_hola_n_o_diez_veces(5)


"""
Sección BONUS
"""

# print(numero3)
# numero3 = 86
# frutas[0] = 'naranja'
# print(persona['hobbies'])
# print(ingredientes_pastel[11])
#   print(booleano)
# frutas.append('manzana')
# frutas.pop(1)