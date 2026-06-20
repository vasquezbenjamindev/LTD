# Lista donde se almacenarán los votos
votos = []
vnum = int(input("¿Cuántos votos desea ingresar? "))
for x in range(vnum):
    print(f"\nVoto {x + 1}")
    nombre1 = input("Nombre del candidato: ")
    mesanum = input("Número de mesa: ")
    voto = {
        "nombre": nombre1,
        "mesa": mesanum
    }
    votos.append(voto)
#conte de votos
resultados = {}
for dato in votos:
    nombre = dato["nombre"]
    if nombre in resultados:
        resultados[nombre] += 1
    else:
        resultados[nombre] = 1
# Buscar ganador
nombre2 = ""
votosmax = 0
for nombre, totalvotos in resultados.items():
    if totalvotos > votosmax:
        votosmax = totalvotos
        nombre2 = nombre
print("\nGanador:", nombre2)
# Porcentaje de votos
print("\nPorcentaje por candidato:")
for nombre, totalvotos in resultados.items():
    porcentaje = (totalvotos * 100) / vnum
    print(nombre, "-", porcentaje, "%")
# Verificar votos duplicados
print("\nVotos duplicados:")
iguales = 0
for i in range(len(votos)):
    for j in range(i + 1, len(votos)):
        if votos[i]["nombre"] == votos[j]["nombre"]:
            if votos[i]["mesa"] == votos[j]["mesa"]:

                print(votos[i]["nombre"],"- Mesa",[i]["mesa"])
                iguales += 1

if iguales == 0:

    print("No se encontraron votos duplicados.")