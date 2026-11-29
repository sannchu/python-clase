# Proyecto: Laboratorio matemático modular
# Autores: Paulo Gomez y Alejandro Sanz

import math
import operaciones


def mostrar_menu() -> None:
    """Muestra las opciones del laboratorio matemático."""
    print("\n======= LABORATORIO MATEMÁTICO =======")
    print("1. Área y perímetro de un rectángulo")
    print("2. Comprobar si un número es par")
    print("3. Calcular factorial de forma iterativa")
    print("4. Calcular factorial de forma recursiva")
    print("5. Mostrar historial")
    print("6. Salir")
    print("7. Ampliaciones voluntarias")


def mostrar_menu_ampliaciones() -> None:
    """Muestra las opciones del submenú de ampliaciones voluntarias."""
    print("\n------- AMPLIACIONES VOLUNTARIAS -------")
    print("1. Área de un círculo")
    print("2. Máximo común divisor")
    print("3. Potencia (recursiva)")
    print("4. Celsius a Fahrenheit")
    print("5. Fahrenheit a Celsius")
    print("6. Comprobar si un número es primo")
    print("7. Borrar el historial")
    print("8. Guardar el historial en un archivo")
    print("9. Comparar factorial iterativo y recursivo")
    print("0. Volver al menú principal")


def leer_decimal_finito(mensaje: str) -> float:
    """Pide un número decimal y lanza ValueError si no es un número finito."""
    valor = float(input(mensaje))
    if not math.isfinite(valor):
        raise ValueError("el valor debe ser finito")
    return valor


def menu_ampliaciones(historial: list[str]) -> None:
    """Ejecuta el submenú de ampliaciones hasta que el usuario vuelve atrás."""
    while True:
        mostrar_menu_ampliaciones()
        opcion = input("Selecciona una opción: ")

        try:
            if opcion == "1":
                radio = leer_decimal_finito("Introduce el radio: ")
                area = operaciones.calcular_area_circulo(radio)
                descripcion = f"Círculo de radio {radio:.2f}: área {area:.2f}"
            elif opcion == "2":
                a = int(input("Introduce el primer entero: "))
                b = int(input("Introduce el segundo entero: "))
                descripcion = f"MCD de {a} y {b}: {operaciones.maximo_comun_divisor(a, b)}"
            elif opcion == "3":
                base = leer_decimal_finito("Introduce la base: ")
                exponente = int(input("Introduce el exponente entero (0 o mayor): "))
                resultado = operaciones.potencia_recursiva(base, exponente)
                descripcion = f"Potencia recursiva: {base:.2f} elevado a {exponente} = {resultado:.2f}"
            elif opcion == "4":
                celsius = leer_decimal_finito("Introduce los grados Celsius: ")
                descripcion = f"{celsius:.2f} °C = {operaciones.celsius_a_fahrenheit(celsius):.2f} °F"
            elif opcion == "5":
                fahrenheit = leer_decimal_finito("Introduce los grados Fahrenheit: ")
                descripcion = f"{fahrenheit:.2f} °F = {operaciones.fahrenheit_a_celsius(fahrenheit):.2f} °C"
            elif opcion == "6":
                numero = int(input("Introduce un número entero: "))
                veredicto = "es primo" if operaciones.es_primo(numero) else "no es primo"
                descripcion = f"El número {numero} {veredicto}."
            elif opcion == "7":
                operaciones.borrar_historial(historial)
                print("Historial borrado.")
                continue
            elif opcion == "8":
                ruta = input("Nombre del archivo (Enter para historial.txt): ").strip() or "historial.txt"
                operaciones.guardar_historial(historial, ruta)
                print(f"Historial guardado en {ruta}.")
                continue
            elif opcion == "9":
                numero = int(input("Introduce un número entero: "))
                if numero < 0:
                    print("Error: el factorial no está definido para números negativos.")
                    continue
                coinciden = operaciones.comparar_factoriales(numero)
                descripcion = (f"Comparación de factoriales de {numero}: "
                               f"{'ambos métodos coinciden' if coinciden else 'los métodos NO coinciden'}")
            elif opcion == "0":
                return
            else:
                print("Opción no válida. Selecciona una opción del 0 al 9.")
                continue
            print(descripcion)
            operaciones.registrar_resultado(historial, descripcion)
        except ValueError as error:
            print(f"Error: valor no válido ({error}).")
        except RecursionError:
            print("Error: el número es demasiado grande para el cálculo recursivo.")
        except OSError as error:
            print(f"Error: no se pudo guardar el archivo ({error}).")


def main() -> None:
    """Ejecuta el menú hasta que el usuario decide salir."""
    # Lista mutable: las funciones de operaciones.py la modifican directamente.
    historial = []

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ")

        # Si el usuario escribe texto donde se espera un número, float/int lanzan ValueError.
        try:
            if opcion == "1":
                # Comprobamos ambas dimensiones antes de calcular.
                base = float(input("Introduce la base: "))
                altura = float(input("Introduce la altura: "))
                # not (x > 0) también rechaza nan; isfinite rechaza inf.
                if not (base > 0 and altura > 0) or not math.isfinite(base) or not math.isfinite(altura):
                    print("Error: la base y la altura deben ser números finitos mayores que cero.")
                    continue
                area = operaciones.calcular_area_rectangulo(base, altura)
                perimetro = operaciones.calcular_perimetro_rectangulo(base, altura)
                if not math.isfinite(area) or not math.isfinite(perimetro):
                    print("Error: las dimensiones son demasiado grandes para calcular el resultado.")
                    continue
                print(f"Área: {area:.2f}")
                print(f"Perímetro: {perimetro:.2f}")
                descripcion = (f"Rectángulo de base {base:.2f} y altura {altura:.2f}: "
                               f"área {area:.2f} y perímetro {perimetro:.2f}")
                operaciones.registrar_resultado(historial, descripcion)

            elif opcion == "2":
                numero = int(input("Introduce un número entero: "))
                paridad = "par" if operaciones.es_par(numero) else "impar"
                descripcion = f"El número {numero} es {paridad}."
                print(descripcion)
                operaciones.registrar_resultado(historial, descripcion)

            elif opcion in ("3", "4"):
                # Misma entrada para ambos factoriales; solo cambia la función llamada.
                numero = int(input("Introduce un número entero: "))
                if numero < 0:
                    print("Error: el factorial no está definido para números negativos.")
                    continue
                if opcion == "3":
                    resultado = operaciones.factorial_iterativo(numero)
                    metodo = "iterativo"
                else:
                    resultado = operaciones.factorial_recursivo(numero)
                    metodo = "recursivo"
                descripcion = f"Factorial {metodo} de {numero}: {resultado}"
                print(descripcion)
                operaciones.registrar_resultado(historial, descripcion)

            elif opcion == "5":
                operaciones.mostrar_historial(historial)
            elif opcion == "6":
                print("Programa finalizado.")
                print("Gracias por utilizar el laboratorio matemático.")
                break
            elif opcion == "7":
                menu_ampliaciones(historial)
            else:
                print("Opción no válida. Selecciona una opción del 1 al 7.")
        except ValueError:
            print("Error: debes introducir un valor numérico válido del tipo solicitado.")
        except RecursionError:
            print("Error: el número es demasiado grande para calcular el factorial recursivo.")


if __name__ == "__main__":
    main()
