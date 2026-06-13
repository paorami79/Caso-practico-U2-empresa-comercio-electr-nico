import pandas as pd
import random

productos = [
    "Laptop", "Mouse", "Teclado", "Monitor",
    "Impresora", "Audifonos", "Webcam",
    "Disco SSD", "Memoria USB", "Tablet"
]

categorias = [
    "Tecnologia",
    "Accesorios",
    "Almacenamiento"
]

regiones = [
    "Cali",
    "Bogota",
    "Medellin",
    "Barranquilla",
    "Cartagena"
]

vendedores = [
    "Juan",
    "Maria",
    "Carlos",
    "Ana",
    "Pedro"
]

datos = []

for i in range(1000):

    producto = random.choice(productos)

    categoria = random.choice(categorias)

    cantidad = random.randint(1, 20)

    costo = random.randint(20, 500)

    precio = costo + random.randint(10, 200)

    region = random.choice(regiones)

    vendedor = random.choice(vendedores)

    cliente = f"Cliente_{i+1}"

    visitas = random.randint(100, 3000)

    fecha = pd.Timestamp(
        2023,
        random.randint(1, 12),
        random.randint(1, 28)
    )

    datos.append([
        producto,
        categoria,
        cantidad,
        precio,
        costo,
        region,
        vendedor,
        fecha,
        cliente,
        visitas
    ])

df = pd.DataFrame(
    datos,
    columns=[
        "Producto",
        "Categoria",
        "Cantidad",
        "Precio_Venta",
        "Costo_Producto",
        "Region",
        "Vendedor",
        "Fecha_Compra",
        "Cliente",
        "Visitas_Sitio"
    ]
)

df.to_csv(
    "ventas_1000.csv",
    index=False
)

print("Archivo ventas_1000.csv generado correctamente")
