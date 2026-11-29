# Memoria — Laboratorio matemático modular

**Módulo:** Programación · 2º CFGS DAW
**Autores:** Paulo Gomez y Alejandro Sanz
**Fecha de entrega:** 🟩 **[FECHA]**

> Leyenda: 🟩 = campo que debéis rellenar vosotros.

---

## 1. Descripción

Aplicación de consola en Python dividida en dos archivos:

- `operaciones.py`: funciones de cálculo y de historial.
- `main.py`: menú, entrada de datos, control de errores y llamadas a `operaciones`.

Ejecución: `python main.py` desde la carpeta del proyecto. Pruebas de las funciones: `python pruebas_individuales.py`.

## 2. Diseño

| Función | Parámetros | Retorno | Finalidad |
|---|---|---|---|
| `mostrar_menu()` | ninguno | ninguno | Muestra las opciones |
| `calcular_area_rectangulo()` | base, altura (decimales) | número decimal | Calcula base × altura |
| `calcular_perimetro_rectangulo()` | base, altura (decimales) | número decimal | Calcula 2 × (base + altura) |
| `es_par()` | número entero | `bool` | Comprueba si es par con `% 2` |
| `factorial_iterativo()` | entero ≥ 0 | entero | Factorial con bucle `for` |
| `factorial_recursivo()` | entero ≥ 0 | entero | Factorial por recursividad |
| `registrar_resultado()` | lista, descripción | ninguno | **Modifica** la lista con `append()` |
| `mostrar_historial()` | lista | ninguno | Muestra el historial o avisa de que está vacío |
| `main()` | ninguno | ninguno | Bucle principal del menú |

- **Funciones que modifican datos recibidos:** `registrar_resultado` (lista mutable).
- **Caso base de la recursión:** `0! = 1`; caso recursivo: `n! = n × (n−1)!`.
- **Datos incorrectos controlados:** texto en lugar de número, base/altura ≤ 0 (también `nan`/`inf`), factorial negativo, opción inexistente, historial vacío, recursión demasiado profunda.

## 3. Paso de argumentos: inmutable vs. mutable

- **Inmutable (entero):** si una función hace `numero += 1`, crea otro entero y lo asigna a su variable local; la variable exterior **no cambia**.
- **Mutable (lista):** `registrar_resultado(historial, descripcion)` recibe la **misma** lista y `append()` la modifica, así que el historial del programa principal **sí cambia**.

## 4. Casos de prueba y resultados

Resultados obtenidos ejecutando el programa (`python main.py`); las funciones se prueban aparte con `python pruebas_individuales.py` (todas OK). Cada caso se demuestra con una captura (apartado 5.3).

| Caso | Operación | Entrada | Resultado esperado | Resultado obtenido | OK |
|---|---|---|---|---|---|
| 1 | Área | base 5, altura 3 | 15 | `Área: 15.00` | ✅ |
| 2 | Perímetro | base 5, altura 3 | 16 | `Perímetro: 16.00` | ✅ |
| 3 | Rectángulo | base 0, altura 3 | Mensaje de error | `Error: la base y la altura deben ser números finitos mayores que cero.` | ✅ |
| 4 | Par o impar | 8 | Par | `El número 8 es par.` | ✅ |
| 5 | Par o impar | 7 | Impar | `El número 7 es impar.` | ✅ |
| 6 | Factorial iterativo | 0 | 1 | `Factorial iterativo de 0: 1` | ✅ |
| 7 | Factorial iterativo | 5 | 120 | `Factorial iterativo de 5: 120` | ✅ |
| 8 | Factorial recursivo | 5 | 120 | `Factorial recursivo de 5: 120` | ✅ |
| 9 | Factorial | −3 | Mensaje de error | `Error: el factorial no está definido para números negativos.` | ✅ |
| 10 | Entrada numérica | `cinco` | Control de `ValueError` | `Error: debes introducir un valor numérico válido del tipo solicitado.` | ✅ |
| 11 | Historial | sin operaciones | Historial vacío | `El historial está vacío.` | ✅ |
| 12 | Menú | opción 9 | Opción no válida | `Opción no válida. Selecciona una opción del 1 al 7.` | ✅ |
| 13 | Iterativo vs. recursivo | 7 | Mismo resultado | Coinciden (`pruebas_individuales.py`) | ✅ |

## 5. Capturas

### 5.1 Menú funcionando

🟩 **[PEGAR AQUÍ LA CAPTURA DEL MENÚ]**
*(Ejecuta `python main.py` y captura el menú con una operación hecha, p. ej. rectángulo 5 y 3.)*

### 5.2 Historial con resultados

🟩 **[PEGAR AQUÍ LA CAPTURA DEL HISTORIAL]**
*(Haz varias operaciones —rectángulo, par/impar, ambos factoriales— y elige la opción 5.)*

### 5.3 Capturas de los casos de prueba

🟩 **[PEGAR AQUÍ LAS CAPTURAS DE LOS CASOS 1–12]**
*(Una por caso o varias casos en una misma captura: área/perímetro 5 y 3, rectángulo con 0, par/impar 8 y 7, factorial iterativo 0 y 5, recursivo 5, factorial −3, texto `cinco`, historial vacío y opción 9.)*

## 6. Trabajo realizado por cada integrante

| Tarea | Responsable inicial | Revisó |
|---|---|---|
| Área, perímetro, `es_par`, `factorial_iterativo` y sus primeras pruebas | Paulo Gomez | Alejandro Sanz |
| `factorial_recursivo`, historial, menú, excepciones y sus primeras pruebas | Alejandro Sanz | Paulo Gomez |
| Intercambio de partes y revisión cruzada | 🟩 [describir] | 🟩 |
| Integración y ejecución de los casos de prueba | Paulo Gomez y Alejandro Sanz | Paulo Gomez y Alejandro Sanz |

### Mejora propuesta por cada integrante

- 🟩 **Paulo Gomez** propone/realiza: [describir una mejora sobre el código del compañero].
- 🟩 **Alejandro Sanz** propone/realiza: [describir una mejora sobre el código del compañero].

*(Mejora ya incorporada durante la revisión: el test de integración detectó un mensaje de error inconsistente en la validación del rectángulo; se unificó el mensaje, se rechazan `nan`/`inf` y se convirtieron los comentarios de `mostrar_menu` y `main` en docstrings.)*

## 7. Ampliaciones voluntarias

Se han realizado **todas**; se acceden desde la opción 7 del menú.

| Ampliación | Función | Opción del submenú |
|---|---|---|
| Área de un círculo | `calcular_area_circulo(radio)` | 1 |
| Máximo común divisor | `maximo_comun_divisor(a, b)` | 2 |
| Potencia recursiva | `potencia_recursiva(base, exponente)` | 3 |
| Celsius a Fahrenheit | `celsius_a_fahrenheit(celsius)` | 4 |
| Fahrenheit a Celsius | `fahrenheit_a_celsius(fahrenheit)` | 5 |
| Números primos | `es_primo(numero)` | 6 |
| Borrar el historial | `borrar_historial(historial)` | 7 |
| Guardar el historial en archivo | `guardar_historial(historial, ruta)` | 8 |
| Comparar iterativo y recursivo | `comparar_factoriales(numero)` | 9 |
| Anotaciones de tipo | en todas las funciones | — |

## 8. Conclusiones

🟩 [Qué habéis aprendido: funciones, parámetros y retorno, recursividad, mutabilidad, control de errores.]
