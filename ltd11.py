#crear diccionaro
agenda = {}
#preguntamos el numero de contactos 
num = int(input("Cuantos contactos quieres agregar?"))
#pedims lo demas
for x in range(num):
    print(f"\nContacto {x+1}:")
    nombre = input("Nombre: ")
    tel = input("telefono: ")
    email = input("Email: ")
    ciudad = input("Ciudad: ")
    agenda[nombre] = {"Telefono": tel, "Email": email, "Ciudad": ciudad}
print(agenda)
#preguntar ciudad
ciudadd = input("De que ciudad te gustaria saber? ")
print(f"Contactos en {ciudadd}")
for nombre, datos in agenda.items():
    if datos["Ciudad"] == ciudadd:
        print(f" {nombre}: {datos}")
