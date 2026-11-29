# Proyecto: Laboratorio matemático modular
# Autores: Paulo Gomez y Alejandro Sanz

# math: aporta pi (círculo) y la raíz entera isqrt (primos).
import math


def _validar_dimensiones(base: float, altura: float) -> None:
    """Comprueba que base y altura son números finitos mayores que cero; si no, lanza ValueError."""
    # Se comprueba primero que sean finitos porque nan no se puede comparar con 0.
    if not (math.isfinite(base) and math.isfinite(altura)):
        raise ValueError("la base y la altura deben ser números finitos.")
    if base <= 0 or altura <= 0:
        raise ValueError("la base y la altura deben ser mayores que cero.")


def calcular_area_rectangulo(base: float, altura: float) -> float:
    """Devuelve el área del rectángulo. Lanza ValueError si base o altura no son válidas."""
    _validar_dimensiones(base, altura)
    # Fórmula: área = base × altura.
    return base * altura


def calcular_perimetro_rectangulo(base: float, altura: float) -> float:
    """Devuelve el perímetro del rectángulo. Lanza ValueError si base o altura no son válidas."""
    _validar_dimensiones(base, altura)
    # Fórmula: perímetro = 2 × (base + altura).
    return 2 * (base + altura)


def es_par(numero: int) -> bool:
    """Devuelve True si el entero es par y False si es impar. Lanza ValueError si no es un entero."""
    # Un decimal como 7.5 no es ni par ni impar.
    if not isinstance(numero, int):
        raise ValueError("el número debe ser un entero.")
    # Es par si el resto de dividir entre 2 es 0; la comparación ya devuelve un bool.
    return numero % 2 == 0


def factorial_iterativo(numero: int) -> int:
    """Devuelve el factorial de un entero no negativo usando un bucle."""
    if numero < 0:
        raise ValueError("el factorial no está definido para números negativos.")
    # Acumulador que parte de 1 (así 0! = 1, porque el bucle no llega a ejecutarse).
    resultado = 1
    # Multiplicamos 1 × 2 × 3 × ... × numero.
    for factor in range(1, numero + 1):
        resultado *= factor
    return resultado


def factorial_recursivo(numero: int) -> int:
    """Devuelve el factorial de un entero no negativo mediante recursividad."""
    if numero < 0:
        raise ValueError("el factorial no está definido para números negativos.")
    # Caso base: 0! = 1. Sin él la recursión no terminaría nunca.
    if numero == 0:
        return 1
    # Caso recursivo: n! = n × (n-1)!  (la función se llama a sí misma con un número menor).
    return numero * factorial_recursivo(numero - 1)


def registrar_resultado(historial: list[str], descripcion: str) -> None:
    """Añade una descripción a la lista de historial recibida."""
    # append modifica la lista original recibida (objeto mutable); por eso no hace falta return.
    historial.append(descripcion)


def mostrar_historial(historial: list[str]) -> None:
    """Muestra las operaciones registradas o indica que el historial está vacío."""
    print("\n========== HISTORIAL ==========")
    # Una lista vacía cuenta como False, así que "not historial" detecta que no hay operaciones.
    if not historial:
        print("El historial está vacío.")
    else:
        # enumerate numera las entradas empezando en 1.
        for indice, descripcion in enumerate(historial, start=1):
            print(f"{indice}. {descripcion}")


# ---------------------------- Ampliaciones voluntarias ----------------------------


def calcular_area_circulo(radio: float) -> float:
    """Devuelve el área de un círculo de radio positivo."""
    if radio <= 0:
        raise ValueError("El radio debe ser mayor que cero.")
    # Fórmula: área = π × radio².
    return math.pi * radio ** 2


def maximo_comun_divisor(a: int, b: int) -> int:
    """Devuelve el máximo común divisor de dos enteros con el algoritmo de Euclides."""
    a, b = abs(a), abs(b)
    if a == 0 and b == 0:
        raise ValueError("El máximo común divisor de 0 y 0 no está definido.")
    # Euclides: se repite (a, b) -> (b, resto) hasta que el resto es 0; el MCD es el último a.
    while b != 0:
        a, b = b, a % b
    return a


def potencia_recursiva(base: float, exponente: int) -> float:
    """Devuelve base elevada a un exponente entero no negativo, de forma recursiva."""
    if exponente < 0:
        raise ValueError("El exponente debe ser un entero mayor o igual que cero.")
    # Caso base: cualquier número elevado a 0 vale 1.
    if exponente == 0:
        return 1
    # Caso recursivo: base^n = base × base^(n-1).
    return base * potencia_recursiva(base, exponente - 1)


def celsius_a_fahrenheit(celsius: float) -> float:
    """Convierte grados Celsius a Fahrenheit."""
    # Fórmula: F = C × 9/5 + 32.
    return celsius * 9 / 5 + 32


def fahrenheit_a_celsius(fahrenheit: float) -> float:
    """Convierte grados Fahrenheit a Celsius."""
    # Fórmula inversa: C = (F - 32) × 5/9.
    return (fahrenheit - 32) * 5 / 9


def es_primo(numero: int) -> bool:
    """Devuelve True si el entero es primo (mayor que 1 y sin divisores propios)."""
    # 0, 1 y los negativos no son primos.
    if numero < 2:
        return False
    # Basta probar divisores hasta la raíz cuadrada del número.
    for divisor in range(2, math.isqrt(numero) + 1):
        if numero % divisor == 0:
            return False
    return True


def borrar_historial(historial: list[str]) -> None:
    """Vacía la lista de historial recibida (modifica el objeto original)."""
    # clear() vacía la misma lista (objeto mutable), así el historial del programa también queda vacío.
    historial.clear()


def guardar_historial(historial: list[str], ruta: str) -> None:
    """Guarda el historial en un archivo de texto, una operación por línea."""
    # "w" crea o sobrescribe el archivo; with lo cierra automáticamente al terminar.
    with open(ruta, "w", encoding="utf-8") as archivo:
        for indice, descripcion in enumerate(historial, start=1):
            archivo.write(f"{indice}. {descripcion}\n")


def comparar_factoriales(numero: int) -> bool:
    """Devuelve True si el factorial iterativo y el recursivo coinciden para el número."""
    # Ejecuta ambos métodos con el mismo número y compara los resultados.
    return factorial_iterativo(numero) == factorial_recursivo(numero)
