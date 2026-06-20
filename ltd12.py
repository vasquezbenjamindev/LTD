lista = []
product1 = int(input("¿Cuántos productos vas a llevar?: "))
x = 0
while x < product1:
    print(f"\nArtículo #{x + 1}:")
    nom = input("Introduce el nombre: ")
    pre = float(input("¿Cuánto cuesta?: "))
    cant = int(input("¿Cuántos te llevas?: "))
    
    item = {"item": nom, "costo_u": pre, "cant": cant}
    lista.append(item)
    x += 1
n = len(lista)
i = 0
while i < n:
    j = 0
    while j < n - 1:
        if lista[j]["costo_u"] < lista[j + 1]["costo_u"]:
            lista[j], lista[j + 1] = lista[j + 1], lista[j]
        j += 1
    i += 1
print("Tu compra")
total1 = 0.0
for articulo in lista:
    mediopago = articulo["costo_u"] * articulo["cant"]
    total1 += mediopago
    print(f"   {articulo['item']},$ {articulo['costo_u']:.2f} c/u, Cantidad: {articulo['cant']}, Subtotal: ${mediopago:.2f}")
print(f"\nSuma total: ${total1:.2f}")
if total1 > 50:
    ahorro = total1 * 0.15
    print(f"Descuento del 15%: -${ahorro:.2f}")
    total1 -= ahorro

print(f"Total a pagar ${total1:.2f}")
