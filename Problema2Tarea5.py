# Matriz de productos

productos = [
    ["Hamburguesa", "Comidas", 25000],
    ["Pizza", "Comidas", 32000],
    ["Jugo Natural", "Bebidas", 8000],
    ["Ensalada", "Comidas", 18000],
    ["Helado", "Postres", 12000],
    ["Café", "Bebidas", 6000]
]

# Configuración de la promoción

categoria_objetivo = "Comidas"
umbral_precio = 15000
descuento = 0.15

# Funcion para calcular el precio final con descuento

def calcular_precio_final(categoria, precio):
    if categoria == categoria_objetivo and precio > umbral_precio:
        precio_final = precio - (precio * descuento)
    else:
        precio_final = precio

    return precio_final

# Mostrar el menú del restaurante con los precios finales

print("MENÚ DEL RESTAURANTE")
print("-" * 90)
print(f"{'Producto':<20}{'Categoría':<15}{'Precio Base':<18}{'Precio Final'}")
print("-" * 90)

for producto in productos:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print(f"{nombre:<20}{categoria:<15}${precio_base:<17}${precio_final:.0f}")