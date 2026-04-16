### 1. Actualizar valores en diccionarios y listas\n")

matriz = [ [10, 15, 20], [3, 7, 14] ]
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"}
]

ciudades = {
    "México": ["Ciudad de México", "Guadalajara", "Cancún"],
    "Chile": ["Santiago", "Concepción", "Viña del Mar"]
}

coordenadas = [
    {"latitud": 8.2588997, "longitud": -84.9399704}
]

matriz[1][0] = 6
cantantes[0]["nombre"] = "Enrique Martin Morales"
ciudades["México"][2] = "Monterrey"
coordenadas[0]["latitud"] = 9.9355431

### 2.

print("\n----------------------------------------------\n- Iterar a través de una lista de diccionarios\n")

def iterarDiccionario(lista):
    for cantante in lista:
        print(f"nombre - {cantante["nombre"]}, pais - {cantante["pais"]}")

iterarDiccionario(cantantes)

### 3.

print("\n----------------------------------------------\n- Obtener valores de una lista de diccionarios\n")

def iterarDiccionario2(llave, lista):
    flag = False
    for i in lista:
        if llave in i:
            flag = True
            print(i[llave])
    if not flag:
        print(f"{llave} no encontrada")

iterarDiccionario2("nombre",cantantes)

### 4.

print("\n--------------------------------------------------------\n- Iterar a través de un diccionario con valores de lista")

costa_rica = {
    "ciudades": ["San José", "Limón", "Cartago", "Puntarenas"],
    "comidas": ["gallo pinto", "casado", "tamales", "chifrijo", "olla de carne"]
}

def imprimirInformacion(diccionario):
    for i in diccionario:
        print()
        print(len(diccionario[i]),i.upper())
        for j in diccionario[i]:
            print(j)

imprimirInformacion(costa_rica)