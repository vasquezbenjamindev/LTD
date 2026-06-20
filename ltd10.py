# Lista Vacia donde se guardaran los dias
dias = []
promedio1 = promedio2 = promedio = promedio3 = 0 #Variable donde se almacenara el promedio de los dias
#Preguntamos a cantidad de dias a ingresar
cdia = int(input("¿Cuántos dias desea ingresar? "))
#Leemos las temperaturas de cada dia
for i in range(cdia):
    print(f"\ncdia {i+1}:")
    dia = input("dia: ")
    temperatura_max = float(input("temperatura_max: "))
    temperatura_min = float(input("temperatura_min: "))
    dias.append((dia, temperatura_max, temperatura_min))
    #Calcular promedios de dias
    promedio += temperatura_max
    promedio3 += temperatura_min
    # Calcular dia mas caliente y mas frio
    if i == 0:
        dia_caliente = (dia, temperatura_max)
        dia_frio = (dia, temperatura_min)
    else:
        if temperatura_max > dia_caliente[1]:
            dia_caliente = (dia, temperatura_max)
        if temperatura_min < dia_frio[1]:
            dia_frio = (dia, temperatura_min)
print(dias)
#Calcular promedios
promedio1 = promedio/cdia
promedio2 = promedio3/cdia
print(f"El promedio de temperatura maximas es: {promedio1:.2f}")
print(f"El promedio de temperatura minimas es: {promedio2:.2f}")
print(f"El dia mas caliente es: {dia_caliente} y el dia mas frio es: {dia_frio}")
#Calcular diferencia de dias
for x in range(cdia):
    if dias[x][1] - dias[x][2] > 10:
        print("Los dias donde la diferencia de temperatura (máx - mín) sea mayor a 10 grados.")
        print(dias[x])




