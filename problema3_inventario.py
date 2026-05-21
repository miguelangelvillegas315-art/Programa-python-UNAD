# Fase 5 - Evaluacion Final POA
# Problema 3: Auditoria de inventario y reabastecimiento
# Autor: Miguel Angel Villegas Correa

# Matriz con la informacion de los articulos:
# [Codigo articulo, Nombre, Stock actual, Stock minimo requerido]
inventario = [
    ["A001", "Teclado", 8, 15],
    ["A002", "Mouse", 25, 20],
    ["A003", "Monitor", 4, 10],
    ["A004", "Cable HDMI", 30, 25],
    ["A005", "Memoria USB", 12, 18],
    ["A006", "Audifonos", 5, 12]
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Calcula la cantidad exacta a pedir para un articulo.
    Si el stock actual es menor al stock minimo, se pide la diferencia.
    Si el stock actual es suficiente, se pide cero.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_lista_pedidos(matriz_inventario):
    """Muestra la lista de articulos que necesitan reabastecimiento."""
    total_articulos = 0
    total_unidades = 0

    print("=" * 70)
    print("LISTA DE PEDIDOS PARA REABASTECIMIENTO")
    print("=" * 70)
    print(f"{'Codigo':<10}{'Articulo':<20}{'Stock':<10}{'Minimo':<10}{'Pedir':<10}")
    print("-" * 70)

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        if cantidad_pedir > 0:
            print(f"{codigo:<10}{nombre:<20}{stock_actual:<10}{stock_minimo:<10}{cantidad_pedir:<10}")
            total_articulos += 1
            total_unidades += cantidad_pedir

    print("-" * 70)
    print("Total de articulos que necesitan reabastecimiento:", total_articulos)
    print("Total de unidades exactas a solicitar:", total_unidades)
    print("=" * 70)


# Ejecucion principal del programa
mostrar_lista_pedidos(inventario)
