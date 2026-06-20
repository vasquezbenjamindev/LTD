pelis=[]
cant=int(input("Cuantas peliculas va a registrar? "))
for i in range(cant):
    print("\nPelicula",i+1)
    titulo=input("Titulo: ")
    genero=input("Genero: ")
    anio=int(input("Año: "))
    nact=int(input("Cuantos actores desea agregar?: "))
    actores=[]
    for j in range(nact):
        actores.append(input("Actor: "))
    datos={"titulo":titulo,"genero":genero,"anio":anio,"actores":actores}
    pelis.append(datos)
gen=input("\nIngrese un genero para buscar: ")
print("\nPeliculas de ese genero:")
for p in pelis:
    if p["genero"].lower()==gen.lower():
        print(p["titulo"])
masvieja=pelis[0]
titulos=[]
print("\nActores por pelicula:")
for p in pelis:
    print(p["titulo"],":",len(p["actores"]))
    if p["anio"]<masvieja["anio"]:
        masvieja=p
    if p["anio"]>=2010:
        titulos.append(p["titulo"])
print("\nPelicula mas antigua:")
print(masvieja["titulo"],"-",masvieja["anio"])
print("\nTitulos desde 2010:")
print(titulos)