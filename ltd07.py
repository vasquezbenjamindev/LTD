estudiantes = {"Maria": [9.2, 7.8, 9.6, 7.0], "Eduardo": [10, 9.5, 9, 10], "Kevin": [9.6, 8.7, 9.1, 7.4], "Daniel": [10, 8.8, 10, 8.3]}
print(estudiantes.keys())
print(estudiantes.values())
for x, y in estudiantes.items():
    promedio = sum(y) / 4
    print(f"El promedio de {x} es: {promedio:.1f}")