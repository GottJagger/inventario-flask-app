import pandas as pd

# Suponiendo que 'datos.csv' es el archivo que contiene tus datos
# Carga la tabla de datos
datos = pd.read_csv('wc-product-export-21-3-2024-1711055288970.csv')

# Lista de SKU que quieres filtrar
skus = [
    "7702985486222",
    "7702985486215",
    "7702985336916",
    "7702985410210",
    "7702985488196",
    "7702985443805",
    "7702985486390",
    "7702985407975",
    "7702985498805",
    "7702985523712",
    "7702985469492",
    "7702985407876",
    "7702985407548",
    "7702985407555",
    "7702985407579",
    "7702985408811",
    "7702985488233",
    "7702985486291",
    "7702985443621",
    "7702985443607",
    "7702985495439",
    "7702985495453",
    "7702985495446",
    "7702985574394-1",
    "7702985574400-1",
    "7702985574417-1",
    "7702985574424-1",
    "7702985505176",
    "7702985505183",
    "7702985505169"
]
# Filtrar la tabla según los SKU
datos_filtrados = datos[datos['SKU'].astype(str).isin(skus)]

# Seleccionar solo las columnas SKU, Nombre e Inventario
datos_filtrados = datos_filtrados[['ID','SKU', 'Nombre', 'Inventario']]

# Guardar los datos filtrados en un nuevo archivo CSV
datos_filtrados.to_csv('datos_filtrados.csv', index=False)

print("Datos filtrados guardados en 'datos_filtrados.csv'")