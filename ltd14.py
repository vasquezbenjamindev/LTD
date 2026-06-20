#Diccionario para almacenar los productos y sus precios
inventario = {}

total_productos = int(input("Ingrese la cantidad de productos: "))

for contador in range(total_productos):
    #nombre y luego 4 precios históricos.
    print(f"\nProducto #{contador + 1}")

    producto = input("Nombre: ")

    historial = ()

    for numero in range(1, 5):
        valor = float(input(f"Precio {numero}: "))
        historial += (valor,)

    inventario[producto] = historial

print("Productos")

for producto in inventario:
    #precio más alto, más bajo y promedio.
    datos = inventario[producto]

    mayor = max(datos)
    menor = min(datos)
    promedio = sum(datos) / 4

    print(f"\nProducto: {producto}")
    print("Precio máximo:", mayor)
    print("Precio mínimo:", menor)
    print("Promedio:", round(promedio, 2))
#Indicar si el precio subió o bajó (comparando primer y último precio).
    if datos[-1] > datos[0]:
        print("Tendencia: el precio aumentó")
    elif datos[-1] < datos[0]:
        print("Tendencia: el precio disminuyó")
    else:
        print("Tendencia: sin cambios")

print("\nproductos con promedio mayor a 500")

for producto, datos in inventario.items():

    promedio = sum(datos) / 4

    if promedio > 500:
        print(f"{producto} -> {round(promedio, 2)}")