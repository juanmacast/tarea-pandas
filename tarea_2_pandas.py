import pandas as pd

ventas = pd.read_csv("ventas (1).csv")
print("Primeras filas de ventas:")
print(ventas.head())

clientes = pd.read_json("clientes.json")
print("\nCantidad total de clientes:")
print(len(clientes))

inventario = pd.read_excel("inventario.xlsx")
print("\nPromedio de stock disponible:")
print(inventario["stock"].mean())

datos = {
    "ventas": ventas,
    "clientes": clientes,
    "inventario": inventario
}

print("\nEstructura combinada creada correctamente.")
