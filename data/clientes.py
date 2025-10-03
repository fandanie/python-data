import json  # Librería estándar para trabajar con archivos JSON

from pycparser.c_ast import While

# 1. Abrir y leer el archivo JSON
with open("clientes.json", mode="r", encoding="utf-8") as file:
    clientes = json.load(file)  # Convierte el JSON a una lista de diccionarios en Python

print("Contenido inicial del JSON:")
for cliente in clientes:
    print(cliente)

# 2. Filtrar clientes por país
print("\nClientes de Colombia:")
clientes_colombia = [c for c in clientes if c["pais"] == "Colombia"]
for cliente in clientes_colombia:
    print(cliente)

# 3. Agregar un nuevo cliente desde el codigo
# nuevo_cliente = {"id": 3, "nombre": "María", "pais": "Argentina"}
# clientes.append(nuevo_cliente)

# 4. Agregar un cliente desde teclado
print("\n--- Agregar nuevo cliente ---")
nuevo_id = len(clientes) + 1  # Asignamos ID automáticamente según la cantidad actual

# validacion para nombre
while True:
    nombre = input("Ingrese el nombre del cliente: ").strip()
    if len(nombre) < 2:
        print("⚠️ El nombre debe tener al menos 2 caracteres. Intente de nuevo.")
    else:
        break

while True:
    pais = input("Ingrese el país del cliente: ").strip()
    if len(pais) < 4:
        print("⚠️ El país debe tener al menos 4 caracteres. Intente de nuevo.")
    else:
        break

cliente_teclado = {"id": nuevo_id, "nombre": nombre, "pais": pais}
clientes.append(cliente_teclado)

# 5. Guardar de nuevo en el archivo JSON
with open("clientes.json", mode="w", encoding="utf-8") as file:
    json.dump(clientes, file, ensure_ascii=False, indent=4)

print("\nNuevo cliente agregado y archivo actualizado.")

print("Contenido Final del JSON:")
for cliente in clientes:
    print(cliente)