nombres = []
for nombre in range(1,6):
    nombres.append(input("Ingresa un nombre: "))
print(nombres)
x = nombres.count("Juan")
print(f"La cantidad de veces que aparece el nombre 'Juan' es : {x}")