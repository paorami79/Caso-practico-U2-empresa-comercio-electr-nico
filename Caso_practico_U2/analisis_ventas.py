import pandas as pd
import matplotlib.pyplot as plt

# ====================================
# 1. CARGA DE DATOS
# ====================================

datos_ventas = pd.read_csv("ventas_1000.csv")

# ====================================
# 2. LIMPIEZA DE DATOS
# ====================================

datos_ventas.columns = datos_ventas.columns.str.strip()

datos_ventas.drop_duplicates(inplace=True)

datos_ventas.dropna(inplace=True)

datos_ventas["Fecha_Compra"] = pd.to_datetime(
    datos_ventas["Fecha_Compra"]
)

# ====================================
# 3. INGENIERIA DE CARACTERISTICAS
# ====================================

datos_ventas["Costo_Total"] = (
    datos_ventas["Cantidad"]
    * datos_ventas["Costo_Producto"]
)

datos_ventas["Ingreso_Total"] = (
    datos_ventas["Cantidad"]
    * datos_ventas["Precio_Venta"]
)

datos_ventas["Beneficio"] = (
    datos_ventas["Ingreso_Total"]
    - datos_ventas["Costo_Total"]
)

datos_ventas["Mes"] = (
    datos_ventas["Fecha_Compra"]
    .dt.strftime("%Y-%m")
)

# ====================================
# 4. INFORMACION GENERAL
# ====================================

print("\nRESUMEN GENERAL")
print(datos_ventas.head())

print("\nCOLUMNAS")
print(datos_ventas.columns)

print("\nESTADISTICAS")
print(datos_ventas.describe())

# ====================================
# 5. VENTAS POR PRODUCTO
# ====================================

ventas_producto = (
    datos_ventas.groupby("Producto")["Cantidad"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10,5))
ventas_producto.plot(kind="bar")

plt.title("Ventas por Producto")
plt.xlabel("Producto")
plt.ylabel("Cantidad Vendida")

plt.tight_layout()
plt.show()

# ====================================
# 6. VENTAS POR REGION
# ====================================

ventas_region = (
    datos_ventas.groupby("Region")["Cantidad"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10,5))
ventas_region.plot(kind="bar")

plt.title("Ventas por Region")
plt.xlabel("Region")
plt.ylabel("Cantidad Vendida")

plt.tight_layout()
plt.show()

# ====================================
# 7. COSTO TOTAL POR MES
# ====================================

costo_mes = (
    datos_ventas.groupby("Mes")["Costo_Total"]
    .sum()
)

plt.figure(figsize=(12,5))
costo_mes.plot(marker="o")

plt.title("Costo Total de Ventas por Mes")
plt.xlabel("Mes")
plt.ylabel("Costo Total")

plt.grid(True)

plt.tight_layout()
plt.show()

# ====================================
# 8. BENEFICIO TOTAL POR MES
# ====================================

beneficio_mes = (
    datos_ventas.groupby("Mes")["Beneficio"]
    .sum()
)

plt.figure(figsize=(12,5))
beneficio_mes.plot(marker="o")

plt.title("Beneficio Total por Mes")
plt.xlabel("Mes")
plt.ylabel("Beneficio")

plt.grid(True)

plt.tight_layout()
plt.show()

# ====================================
# 9. PRODUCTOS MAS VENDIDOS
# ====================================

top_productos = (
    datos_ventas.groupby("Producto")["Cantidad"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10,5))
top_productos.plot(kind="bar")

plt.title("Top 10 Productos Mas Vendidos")
plt.xlabel("Producto")
plt.ylabel("Cantidad")

plt.tight_layout()
plt.show()

# ====================================
# 10. BENEFICIOS POR PRODUCTO
# ====================================

beneficios_producto = (
    datos_ventas.groupby("Producto")["Beneficio"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10,5))
beneficios_producto.plot(kind="bar")

plt.title("Beneficios por Producto")
plt.xlabel("Producto")
plt.ylabel("Beneficio")

plt.tight_layout()
plt.show()

# ====================================
# 11. TABLAS RESUMEN
# ====================================

print("\nVENTAS POR PRODUCTO")
print(ventas_producto)

print("\nVENTAS POR REGION")
print(ventas_region)

print("\nBENEFICIO POR PRODUCTO")
print(beneficios_producto)

print("\nTOP PRODUCTOS")
print(top_productos)
print("\nESTADÍSTICAS RESUMEN")
print("Ventas totales:", datos_ventas["Cantidad"].sum())
print("Costo total:", datos_ventas["Costo_Total"].sum())
print("Beneficio total:", datos_ventas["Beneficio"].sum())