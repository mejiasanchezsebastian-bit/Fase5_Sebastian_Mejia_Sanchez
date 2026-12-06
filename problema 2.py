
# Nombre del estudiante: Sebastian Mejia
# Curso: Fundamentos de Programacion
# Fase 5 - Evaluacion Final POA
# Problema 2: Promocion de productos de un restaurante

# Constantes del programa
DESCUENTO = 0.15
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL_PRECIO = 25000

# Matriz con los productos del restaurante
menu = [
    ["Bandeja paisa", "Platos fuertes", 32000],
    ["Hamburguesa", "Platos fuertes", 28000],
    ["Pasta", "Platos fuertes", 24000],
    ["Ensalada", "Entradas", 18000],
    ["Limonada", "Bebidas", 8000],
    ["Cheesecake", "Postres", 12000],
    ["Pizza", "Platos fuertes", 25000]
]


# Funcion para calcular el precio final
def calcular_precio_final(producto):
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Verificar si cumple las condiciones de la promocion
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        precio_final = precio_base - (precio_base * DESCUENTO)
    else:
        precio_final = precio_base

    return precio_final


# Funcion principal para mostrar los resultados
def mostrar_menu():
    print("==============================================")
    print("       PROMOCION DEL RESTAURANTE")
    print("==============================================")
    print("Descuento: 15%")
    print("Categoria objetivo:", CATEGORIA_OBJETIVO)
    print("Umbral de precio: $", UMBRAL_PRECIO)
    print("----------------------------------------------")

    # Recorrer todos los productos de la matriz
    for producto in menu:
        nombre = producto[0]
        precio_base = producto[2]

        # Calcular el precio final del producto
        precio_final = calcular_precio_final(producto)

        print("Producto:", nombre)
        print("Precio base: $", format(precio_base, ","))
        print("Precio final: $", format(precio_final, ","))
        print("----------------------------------------------")


# Ejecutar el programa
mostrar_menu()
