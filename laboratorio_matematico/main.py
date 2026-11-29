# Proyecto: Laboratorio matemático modular
# Autores: Paulo Gomez y Alejandro Sanz

# math: se usa para comprobar que los números introducidos son finitos (no nan ni inf).
# operaciones: módulo propio con todas las funciones de cálculo y de historial.
import math
import operaciones

# Mensaje común para cualquier dato que no sea un número del tipo pedido.
MENSAJE_NO_NUMERICO = "debes introducir un valor numérico válido del tipo solicitado."


def mostrar_menu() -> None:
    """Muestra las opciones del laboratorio matemático."""
    # Solo imprime: no recibe datos ni devuelve nada.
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


def leer_entero(mensaje: str) -> int:
    """Pide un número entero al usuario y lanza ValueError si escribe otra cosa."""
    try:
        return int(input(mensaje))
    except ValueError:
        # Cambiamos el mensaje técnico de Python por uno claro para el usuario.
        raise ValueError(MENSAJE_NO_NUMERICO) from None


def leer_decimal(mensaje: str) -> float:
    """Pide un número decimal finito al usuario y lanza ValueError si no lo es."""
    try:
        valor = float(input(mensaje))
    except ValueError:
        raise ValueError(MENSAJE_NO_NUMERICO) from None
    # float() acepta "nan" e "inf"; los rechazamos porque no son números válidos aquí.
    if not math.isfinite(valor):
        raise ValueError(MENSAJE_NO_NUMERICO)
    return valor


def opcion_rectangulo(historial: list[str]) -> None:
    """Opción 1: pide base y altura, muestra área y perímetro y los registra en el historial."""
    base = leer_decimal("Introduce la base: ")
    altura = leer_decimal("Introduce la altura: ")
    # operaciones.py valida que sean mayores que cero y lanza ValueError si no lo son.
    area = operaciones.calcular_area_rectangulo(base, altura)
    perimetro = operaciones.calcular_perimetro_rectangulo(base, altura)
    # Medidas enormes pueden desbordar a inf; lo tratamos como un error más.
    if not math.isfinite(area) or not math.isfinite(perimetro):
        raise ValueError("las dimensiones son demasiado grandes para calcular el resultado.")
    # Resultados decimales con dos cifras (:.2f).
    print(f"Área: {area:.2f}")
    print(f"Perímetro: {perimetro:.2f}")
    descripcion = (f"Rectángulo de base {base:.2f} y altura {altura:.2f}: "
                   f"área {area:.2f} y perímetro {perimetro:.2f}")
    operaciones.registrar_resultado(historial, descripcion)


def opcion_par(historial: list[str]) -> None:
    """Opción 2: pide un entero, indica si es par o impar y lo registra en el historial."""
    numero = leer_entero("Introduce un número entero: ")
    # es_par() devuelve un bool; lo convertimos en texto para el mensaje.
    paridad = "par" if operaciones.es_par(numero) else "impar"
    descripcion = f"El número {numero} es {paridad}."
    print(descripcion)
    operaciones.registrar_resultado(historial, descripcion)


def opcion_factorial(historial: list[str], recursivo: bool) -> None:
    """Opciones 3 y 4: calcula el factorial de forma iterativa o recursiva y lo registra."""
    numero = leer_entero("Introduce un número entero: ")
    # Misma entrada para ambos métodos; solo cambia la función llamada.
    # Si el número es negativo, la función lanza ValueError y lo muestra main().
    if recursivo:
        resultado = operaciones.factorial_recursivo(numero)
        metodo = "recursivo"
    else:
        resultado = operaciones.factorial_iterativo(numero)
        metodo = "iterativo"
    descripcion = f"Factorial {metodo} de {numero}: {resultado}"
    print(descripcion)
    operaciones.registrar_resultado(historial, descripcion)


def menu_ampliaciones(historial: list[str]) -> None:
    """Ejecuta el submenú de ampliaciones hasta que el usuario vuelve atrás."""
    # Cada opción calcula y construye "descripcion"; al final del bucle se muestra y se guarda en el historial.
    while True:
        mostrar_menu_ampliaciones()
        opcion = input("Selecciona una opción: ")

        try:
            # Opción 1: área del círculo (el radio debe ser > 0, lo comprueba operaciones.py).
            if opcion == "1":
                radio = leer_decimal("Introduce el radio: ")
                area = operaciones.calcular_area_circulo(radio)
                descripcion = f"Círculo de radio {radio:.2f}: área {area:.2f}"
            # Opción 2: máximo común divisor de dos enteros.
            elif opcion == "2":
                a = leer_entero("Introduce el primer entero: ")
                b = leer_entero("Introduce el segundo entero: ")
                descripcion = f"MCD de {a} y {b}: {operaciones.maximo_comun_divisor(a, b)}"
            # Opción 3: potencia calculada con recursividad (exponente entero >= 0).
            elif opcion == "3":
                base = leer_decimal("Introduce la base: ")
                exponente = leer_entero("Introduce el exponente entero (0 o mayor): ")
                resultado = operaciones.potencia_recursiva(base, exponente)
                descripcion = f"Potencia recursiva: {base:.2f} elevado a {exponente} = {resultado:.2f}"
            # Opciones 4 y 5: conversión de temperaturas en los dos sentidos.
            elif opcion == "4":
                celsius = leer_decimal("Introduce los grados Celsius: ")
                descripcion = f"{celsius:.2f} °C = {operaciones.celsius_a_fahrenheit(celsius):.2f} °F"
            elif opcion == "5":
                fahrenheit = leer_decimal("Introduce los grados Fahrenheit: ")
                descripcion = f"{fahrenheit:.2f} °F = {operaciones.fahrenheit_a_celsius(fahrenheit):.2f} °C"
            # Opción 6: comprobar si un número es primo.
            elif opcion == "6":
                numero = leer_entero("Introduce un número entero: ")
                veredicto = "es primo" if operaciones.es_primo(numero) else "no es primo"
                descripcion = f"El número {numero} {veredicto}."
            # Opciones 7 y 8: borrar o guardar el historial; no añaden nada al historial, por eso hacen continue.
            elif opcion == "7":
                operaciones.borrar_historial(historial)
                print("Historial borrado.")
                continue
            elif opcion == "8":
                ruta = input("Nombre del archivo (Enter para historial.txt): ").strip() or "historial.txt"
                operaciones.guardar_historial(historial, ruta)
                print(f"Historial guardado en {ruta}.")
                continue
            # Opción 9: comprueba que el factorial iterativo y el recursivo dan lo mismo.
            elif opcion == "9":
                numero = leer_entero("Introduce un número entero: ")
                coinciden = operaciones.comparar_factoriales(numero)
                descripcion = (f"Comparación de factoriales de {numero}: "
                               f"{'ambos métodos coinciden' if coinciden else 'los métodos NO coinciden'}")
            # Opción 0: sale del submenú y vuelve al menú principal.
            elif opcion == "0":
                return
            else:
                print("Opción no válida. Selecciona una opción del 0 al 9.")
                continue
            # Se llega aquí solo si la opción fue válida: mostramos y registramos el resultado.
            print(descripcion)
            operaciones.registrar_resultado(historial, descripcion)
        # Errores controlados: dato no válido, recursión excesiva y fallo al escribir el archivo.
        except ValueError as error:
            print(f"Error: {error}")
        except RecursionError:
            print("Error: el número es demasiado grande para el cálculo recursivo.")
        except OSError as error:
            print(f"Error: no se pudo guardar el archivo ({error}).")


def main() -> None:
    """Ejecuta el menú hasta que el usuario decide salir."""
    # Lista mutable: las funciones de operaciones.py la modifican directamente.
    historial = []

    # Bucle principal: se repite el menú hasta que el usuario elige la opción 6.
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ")

        # Cualquier ValueError (texto no numérico o dato fuera de rango) llega aquí desde las funciones.
        try:
            # Opciones 1-4: cada una tiene su función, que pide los datos y llama a operaciones.
            if opcion == "1":
                opcion_rectangulo(historial)
            elif opcion == "2":
                opcion_par(historial)
            elif opcion == "3":
                opcion_factorial(historial, recursivo=False)
            elif opcion == "4":
                opcion_factorial(historial, recursivo=True)
            # Opción 5: muestra la lista del historial (o avisa de que está vacía).
            elif opcion == "5":
                operaciones.mostrar_historial(historial)
            # Opción 6: despedida y salida del bucle con break.
            elif opcion == "6":
                print("Programa finalizado.")
                print("Gracias por utilizar el laboratorio matemático.")
                break
            # Opción 7: submenú de ampliaciones voluntarias (comparte la misma lista de historial).
            elif opcion == "7":
                menu_ampliaciones(historial)
            # Cualquier otra entrada no es una opción del menú.
            else:
                print("Opción no válida. Selecciona una opción del 1 al 7.")
        except ValueError as error:
            print(f"Error: {error}")
        # Python limita la profundidad de recursión: un factorial recursivo enorme la supera.
        except RecursionError:
            print("Error: el número es demasiado grande para calcular el factorial recursivo.")


# Solo ejecuta el programa si se lanza este archivo directamente (no al importarlo desde otro archivo, como pruebas_individuales.py).
if __name__ == "__main__":
    main()
