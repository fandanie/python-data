import csv

# Abrir archivo CSV en modo lectura
with open("ventas.csv", mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)  # cada fila será un diccionario
    ventas = list(reader)

print("Ventas leídas desde el CSV:")
for v in ventas:
    print(v)
