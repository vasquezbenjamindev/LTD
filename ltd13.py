
estudiantes = []
#ingresar numero de estudioantes
nest = int(input("Cuantos estudiantes se van a registrar? "))
for i in range(nest):
    print(f"Estudiante {i + 1}:")
    nombre_alumno = input("Nombre: ")
    #Preguntar nombres y notas
    notas = []
    for j in range(4):
        nota1 = float(input(f"Nota {j + 1}: "))
        notas.append(nota1)
    ficha = {"alumno": nombre_alumno, "calificaciones": notas}
    #guardarlo ejn una lista de dicciopanrios
    estudiantes.append(ficha)

#Calcular promedios
maxprome = -1.0
mejor = ""
minimoprom = 101.0
peor = ""
todo = 0.0

print(" Estudiantes Aprobados (Nota >= 70")
for persona in estudiantes:

    suma = sum(persona["calificaciones"])
    promedio1 = suma / 4
    todo += promedio1
    if promedio1 >= 70.0:
        print(f"Nombre: {persona['alumno']} | Promedio: {promedio1:.1f}")
    if promedio1 > maxprome:
        maxprome = promedio1
        mejor = persona["alumno"]
    if promedio1 < minimoprom:
        minimoprom = promedio1
        peor = persona["alumno"]

promedio2 = todo / nest

#Mostrar mejor promedio, peor promedio, estudiantes aprobados (≥70) y promedio general del curso.
print(f"Promedio general del curso: {promedio2:.1f}")
print(f"Mejor promedio: {mejor} ({maxprome:.1f})")
print(f"Peor promedio: {peor} ({minimoprom:.1f})")
