# Proyecto: Laboratorio matemático modular
# Autores: pendiente de completar por los integrantes


def calcular_area_rectangulo(base, altura):
    """Devuelve el área del rectángulo."""
    return base * altura


def calcular_perimetro_rectangulo(base, altura):
    """Devuelve el perímetro del rectángulo."""
    return 2 * (base + altura)


def es_par(numero):
    """Devuelve True si el entero es par y False si es impar."""
    return numero % 2 == 0


def factorial_iterativo(numero):
    """Devuelve el factorial de un entero no negativo usando un bucle."""
    if numero < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    resultado = 1
    for factor in range(1, numero + 1):
        resultado *= factor
    return resultado


def factorial_recursivo(numero):
    """Devuelve el factorial de un entero no negativo mediante recursividad."""
    if numero < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    if numero == 0:
        return 1
    return numero * factorial_recursivo(numero - 1)


def registrar_resultado(historial, descripcion):
    """Añade una descripción a la lista de historial recibida."""
    historial.append(descripcion)


def mostrar_historial(historial):
    """Muestra las operaciones registradas o indica que el historial está vacío."""
    print("\n========== HISTORIAL ==========")
    if not historial:
        print("El historial está vacío.")
    else:
        for indice, descripcion in enumerate(historial, start=1):
            print(f"{indice}. {descripcion}")
