# Proyecto: Laboratorio matemático modular
# Autores: pendiente de completar por los integrantes

import math
import operaciones


def mostrar_menu():
    """Muestra las opciones del laboratorio matemático."""
    print("\n======= LABORATORIO MATEMÁTICO =======")
    print("1. Área y perímetro de un rectángulo")
    print("2. Comprobar si un número es par")
    print("3. Calcular factorial de forma iterativa")
    print("4. Calcular factorial de forma recursiva")
    print("5. Mostrar historial")
    print("6. Salir")


def main():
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
            else:
                print("Opción no válida. Selecciona una opción del 1 al 6.")
        except ValueError:
            print("Error: debes introducir un valor numérico válido del tipo solicitado.")
        except RecursionError:
            print("Error: el número es demasiado grande para calcular el factorial recursivo.")


if __name__ == "__main__":
    main()
