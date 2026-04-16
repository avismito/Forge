ventas = [
    {
        "fecha" : "2024-01-10",
        "producto" : "Pan",
        "cantidad" : 5,
        "precio" : 700.00},
    {
        "fecha" : "2024-01-10",
        "producto" : "Arroz",
        "cantidad" : 3,
        "precio" : 1200.00},
    {
        "fecha" : "2024-02-27",
        "producto" : "Pan",
        "cantidad" : 2,
        "precio" : 900.00},
    {
        "fecha" : "2024-02-27",
        "producto" : "Arroz",
        "cantidad" : 7,
        "precio" : 1550.00}
]

total_ventas = 0
for producto in ventas:
    total_ventas += producto["precio"] * producto["cantidad"]

print(f"Total ingresos: ${total_ventas}")

ventas_por_producto = {}

for venta in ventas:
    nombre_prod = venta["producto"]
    cant_vendida = venta["cantidad"]
    if nombre_prod in ventas_por_producto:
        ventas_por_producto[nombre_prod] += cant_vendida
    else:
        ventas_por_producto[nombre_prod] = cant_vendida

mas_vendido = ""
max_cantidad = 0

for producto in ventas_por_producto:
    if ventas_por_producto[producto] > max_cantidad:
        mas_vendido = producto
        max_cantidad = ventas_por_producto[producto]

print(f"Producto más vendido: {mas_vendido} - {max_cantidad} unidades")

precios_por_producto = {
    # "nombre_prod" : (suma, cant_total)
}

for venta in ventas:
    if venta["producto"] in precios_por_producto:
        suma_aux, cant_aux = precios_por_producto[venta["producto"]]
        nueva_suma = suma_aux + venta["cantidad"] * venta["precio"]
        nueva_cant = cant_aux + venta["cantidad"]
        precios_por_producto[venta["producto"]] = (nueva_suma, nueva_cant)
    else:
        precios_por_producto[venta["producto"]] = (venta["precio"]*venta["cantidad"], venta["cantidad"])

for producto in precios_por_producto:
    promedio = precios_por_producto[producto][0] / precios_por_producto[producto][1]
    print(f"El precio promedio de {producto} es ${promedio:.2f}")

ingresos_por_dia = {
    # "fecha" : ingresos
}

for venta in ventas:
    if venta["fecha"] in ingresos_por_dia:
        ingresos_por_dia[venta["fecha"]] += venta["precio"] * venta["cantidad"]
    else:
        ingresos_por_dia[venta["fecha"]] = venta["precio"] * venta["cantidad"]

for fecha in ingresos_por_dia:
    print(f"Ingresos en fecha {fecha}: ${ingresos_por_dia[fecha]}")

resumen_ventas = {
    # "producto" : {
    #   "cantidad_total" : cantidad,
    #   "ingresos_totales" : ingresos,
    #   "precio_promedio" : promedio,
    # }
}

for producto in precios_por_producto:
    cantidad = precios_por_producto[producto][1]
    ingresos = precios_por_producto[producto][0]
    promedio = ingresos / cantidad

    resumen_ventas[producto] = {
        "cantidad_total" : cantidad,
        "ingresos_totales" : ingresos,
        "precio_promedio" : promedio
    }