lista = []
cant = int(input("Cuantas tareas va a ingresar? "))
for x in range(cant):
    print("\nTarea", x + 1)
    texto = input("Que tarea es?: ")
    nivel = input("Prioridad (alta/media/baja): ")
    estado = input("Estado (pendiente/completada): ")
    lista.append((x + 1, texto, nivel, estado))
print("\nTareas pendientes:")
for nivel in ["alta", "media", "baja"]:
    for tarea in lista:
        if tarea[2].lower() == nivel and tarea[3].lower() == "pendiente":
            print(tarea)
buscar = int(input("\nDigite el ID que desea completar: "))
for i in range(len(lista)):
    if lista[i][0] == buscar:
        lista[i] = (lista[i][0], lista[i][1], lista[i][2], "completada")
        print("Cambio realizado")
hechas = 0
for tarea in lista:
    if tarea[3].lower() == "completada":
        hechas += 1
porcentaje = hechas * 100 / len(lista)

print("\nTareas completadas:", round(porcentaje, 1), "%")