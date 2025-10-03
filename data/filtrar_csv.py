import csv

ventas_filtradas = []

with open("ventas.csv", mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        # Convertir precio a float para poder filtrar
        if float(row["precio"]) > 20:
            ventas_filtradas.append(row)

# Guardar el resultado en otro archivo
with open("ventas_filtradas.csv", mode="w", newline="", encoding="utf-8") as file:
    fieldnames = ["fecha", "producto", "cantidad", "precio"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(ventas_filtradas)

print("Archivo ventas_filtradas.csv creado con éxito")