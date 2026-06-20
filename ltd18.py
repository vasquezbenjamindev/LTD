ventas={}
orden=[]
n=int(input("Cuantos meses desea ingresar? "))
for x in range(n):
    mes=input("\nNombre del mes: ")
    orden.append(mes)
    dias=[]
    for y in range(4):
        v=float(input("Venta: "))
        dias.append(v)
    ventas[mes]=dias
print("\nResumen")
totales={}
for mes in ventas:
    total=sum(ventas[mes])
    prom=total/len(ventas[mes])

    print(mes)
    print("Total:",total)
    print("Promedio:",round(prom,2))

    totales[mes]=total
mayor=max(totales,key=totales.get)
menor=min(totales,key=totales.get)
print("\nMes con mas ventas:",mayor)
print("Mes con menos ventas:",menor)
print("\nCambios entre meses")
for i in range(len(orden)-1):
    m1=orden[i]
    m2=orden[i+1]
    t1=totales[m1]
    t2=totales[m2]
    cambio=((t2-t1)/t1)*100
    if cambio>=0:
        print(m1,"->",m2,": +",round(cambio,1),"%")
    else:
        print(m1,"->",m2,":",round(cambio,1),"%")