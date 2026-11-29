# Laboratorio matemático modular

## Ejecución y pruebas

Ejecuta `python main.py` desde esta carpeta. El menú se repite hasta elegir 6; el historial se conserva durante esa ejecución. Para probar las funciones por separado, usa `python pruebas_individuales.py`.

## Diseño

| Función | Parámetros | Retorno y finalidad |
|---|---|---|
| mostrar_menu | Ninguno | No devuelve resultado; muestra las opciones. |
| calcular_area_rectangulo | base, altura | Devuelve base por altura. |
| calcular_perimetro_rectangulo | base, altura | Devuelve dos veces la suma de base y altura. |
| es_par | numero entero | Devuelve un booleano según el resto de dividir entre 2. |
| factorial_iterativo | entero no negativo | Devuelve el factorial calculado con un bucle. |
| factorial_recursivo | entero no negativo | Devuelve el factorial mediante llamadas a sí misma. |
| registrar_resultado | historial, descripcion | No devuelve resultado; añade la descripción a la lista. |
| mostrar_historial | historial | No devuelve resultado; muestra la lista o avisa de que está vacía. |
| calcular_area_circulo | radio | Ampliación: devuelve π·r². |
| maximo_comun_divisor | a, b | Ampliación: MCD con Euclides. |
| potencia_recursiva | base, exponente | Ampliación: potencia por recursividad. |
| celsius_a_fahrenheit / fahrenheit_a_celsius | grados | Ampliación: conversión de temperatura. |
| es_primo | numero entero | Ampliación: devuelve un booleano. |
| borrar_historial | historial | Ampliación: vacía la lista recibida. |
| guardar_historial | historial, ruta | Ampliación: escribe el historial en un archivo. |
| comparar_factoriales | numero entero | Ampliación: True si iterativo y recursivo coinciden. |

Las ampliaciones están en la opción 7 del menú (submenú).

`operaciones.py` valida los datos (base y altura mayores que cero, enteros, factorial no negativo) y lanza `ValueError`; `main.py` pide los datos con funciones pequeñas (`leer_entero`, `leer_decimal`, `opcion_rectangulo`, `opcion_par`, `opcion_factorial`) y captura los errores con `try-except` en `main()`, de modo que cada regla está escrita una sola vez. Los factoriales rechazan números negativos; el caso base recursivo es `0! = 1`. Python limita la profundidad de recursión, por lo que el programa informa si el número es demasiado grande para el método recursivo.

## Casos de prueba

Los siguientes casos se prueban ejecutando `python main.py`; los resultados se documentan con capturas en `MEMORIA.md`.

| Operación | Entrada | Resultado esperado |
|---|---|---|
| Área / perímetro | 5 y 3 | 15 / 16 |
| Rectángulo | 2.5 y 1.2 | Área 3.00; perímetro 7.40 |
| Rectángulo | 0 y 3 | Mensaje de error |
| Paridad | 8 / 7 | Par / impar |
| Factorial iterativo | 0 / 5 | 1 / 120 |
| Factorial recursivo | 0 / 5 | 1 / 120 |
| Factorial | -3 | Mensaje de error |
| Entrada numérica | cinco | Mensaje de error |
| Historial | Sin operaciones | El historial está vacío. |
| Menú | 9 | Opción no válida |
| Historial | Tras varios cálculos | Resultados numerados en orden |
| Salida | 6 | Mensaje de despedida |

## Para explicar en clase

El factorial iterativo multiplica los números desde 1 hasta el número dado, partiendo del acumulador 1. El recursivo reduce el problema: `n! = n * (n-1)!`; al llegar a cero devuelve 1 y las llamadas pendientes multiplican sus resultados.

Los enteros son inmutables: si una función hace `numero += 1`, crea y asigna otro entero a su variable local, sin cambiar la variable exterior. Una lista es mutable: `registrar_resultado` recibe la misma lista y `append` modifica su contenido, de modo que el historial del programa también cambia.

## Entrega y trabajo en pareja

- Autores: Paulo Gomez y Alejandro Sanz (cabecera de `main.py` y `operaciones.py`).
- Añadid aquí el reparto real de tareas, las revisiones y mejoras que haya hecho cada integrante; ambos debéis poder explicar todo el programa.
- Ejecutad el programa y tomad una captura del menú y otra del historial con resultados para adjuntarlas a la entrega.
