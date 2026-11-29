# Proyecto: Laboratorio matemático modular
# Autores: Paulo Gomez y Alejandro Sanz

import math


def calcular_area_rectangulo(base: float, altura: float) -> float:
    """Devuelve el área del rectángulo."""
    return base * altura


def calcular_perimetro_rectangulo(base: float, altura: float) -> float:
    """Devuelve el perímetro del rectángulo."""
    return 2 * (base + altura)


def es_par(numero: int) -> bool:
    """Devuelve True si el entero es par y False si es impar."""
    return numero % 2 == 0


def factorial_iterativo(numero: int) -> int:
    """Devuelve el factorial de un entero no negativo usando un bucle."""
    if numero < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    resultado = 1
    for factor in range(1, numero + 1):
        resultado *= factor
    return resultado


def factorial_recursivo(numero: int) -> int:
    """Devuelve el factorial de un entero no negativo mediante recursividad."""
    if numero < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    if numero == 0:
        return 1
    return numero * factorial_recursivo(numero - 1)


def registrar_resultado(historial: list[str], descripcion: str) -> None:
    """Añade una descripción a la lista de historial recibida."""
    historial.append(descripcion)


def mostrar_historial(historial: list[str]) -> None:
    """Muestra las operaciones registradas o indica que el historial está vacío."""
    print("\n========== HISTORIAL ==========")
    if not historial:
        print("El historial está vacío.")
    else:
        for indice, descripcion in enumerate(historial, start=1):
            print(f"{indice}. {descripcion}")


# ---------------------------- Ampliaciones voluntarias ----------------------------


def calcular_area_circulo(radio: float) -> float:
    """Devuelve el área de un círculo de radio positivo."""
    if radio <= 0:
        raise ValueError("El radio debe ser mayor que cero.")
    return math.pi * radio ** 2


def maximo_comun_divisor(a: int, b: int) -> int:
    """Devuelve el máximo común divisor de dos enteros con el algoritmo de Euclides."""
    a, b = abs(a), abs(b)
    if a == 0 and b == 0:
        raise ValueError("El máximo común divisor de 0 y 0 no está definido.")
    while b != 0:
        a, b = b, a % b
    return a


def potencia_recursiva(base: float, exponente: int) -> float:
    """Devuelve base elevada a un exponente entero no negativo, de forma recursiva."""
    if exponente < 0:
        raise ValueError("El exponente debe ser un entero mayor o igual que cero.")
    if exponente == 0:
        return 1
    return base * potencia_recursiva(base, exponente - 1)


def celsius_a_fahrenheit(celsius: float) -> float:
    """Convierte grados Celsius a Fahrenheit."""
    return celsius * 9 / 5 + 32


def fahrenheit_a_celsius(fahrenheit: float) -> float:
    """Convierte grados Fahrenheit a Celsius."""
    return (fahrenheit - 32) * 5 / 9


def es_primo(numero: int) -> bool:
    """Devuelve True si el entero es primo (mayor que 1 y sin divisores propios)."""
    if numero < 2:
        return False
    for divisor in range(2, math.isqrt(numero) + 1):
        if numero % divisor == 0:
            return False
    return True


def borrar_historial(historial: list[str]) -> None:
    """Vacía la lista de historial recibida (modifica el objeto original)."""
    historial.clear()


def guardar_historial(historial: list[str], ruta: str) -> None:
    """Guarda el historial en un archivo de texto, una operación por línea."""
    with open(ruta, "w", encoding="utf-8") as archivo:
        for indice, descripcion in enumerate(historial, start=1):
            archivo.write(f"{indice}. {descripcion}\n")


def comparar_factoriales(numero: int) -> bool:
    """Devuelve True si el factorial iterativo y el recursivo coinciden para el número."""
    return factorial_iterativo(numero) == factorial_recursivo(numero)
