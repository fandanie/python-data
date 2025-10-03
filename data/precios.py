# Lista base de precios
precios = [25, 180, 50, 75, 12]

print("Lista original de precios:")
print(precios)

# 1. Lista con precios con IVA del 19%
# Fórmula: precio * 1.19
precios_con_iva = [precio * 1.19 for precio in precios]

print("\nPrecios con IVA (19%):")
print(precios_con_iva)

# 2. Lista con solo los precios mayores a 50
precios_mayores_50 = [precio for precio in precios if precio > 50]

print("\nPrecios mayores a 50:")
print(precios_mayores_50)

# 3. Lista de tuplas (precio, precio*0.9) aplicando un 10% de descuento
# Cada elemento será una tupla con (precio_original, precio_con_descuento)
precios_con_descuento = [(precio, precio * 0.9) for precio in precios]

print("\nPrecios con 10% de descuento (tuplas):")
print(precios_con_descuento)
