inventario = {"manzanas": 50, "bananas": 30, "naranjas": 25}
print(inventario)
inventario.update({"manzanas": inventario.get("manzanas") - 10})
print(inventario)
inventario.update({"kiwi": 15})
print(inventario)