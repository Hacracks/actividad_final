# Estudiante: Eduin Jose Sanchez Nava
# Grupo: 213022_84
# Programa: Ingeniería de Sistemas
# SISTEMA DE CONTROL DE INVENTARIO
# Fase 5 - Fundamentos de Programacion
# Problema 3

# Matriz: [Codigo, Nombre, Stock actual, Stock minimo]
inventario = [
    ["A001", "Teclado", 5, 15],
    ["A002", "Mouse", 20, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "Memoria RAM", 7, 12],
    ["A005", "Disco SSD", 15, 15]
]


def calcular_reabastecimiento(stock_actual, stock_minimo):
    """Calcula las unidades necesarias para alcanzar el stock minimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_informe(inventario):
    """Recorre el inventario y muestra la cantidad que debe solicitarse."""
    print("=" * 52)
    print("        SISTEMA DE CONTROL DE INVENTARIO")
    print("=" * 52)
    print(f'{"CODIGO":<10}{"ARTICULO":<18}{"STOCK":>8}{"MINIMO":>8}{"PEDIR":>8}')
    print("-" * 52)

    total_pedir = 0
    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad = calcular_reabastecimiento(stock_actual, stock_minimo)
        total_pedir += cantidad
        print(f"{codigo:<10}{nombre:<18}{stock_actual:>8}{stock_minimo:>8}{cantidad:>8}")

    print("-" * 52)
    print(f"Total de unidades a solicitar: {total_pedir}")
    print("=" * 52)


if __name__ == "__main__":
    generar_informe(inventario)
