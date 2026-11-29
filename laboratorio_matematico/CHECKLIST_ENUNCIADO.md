# Checklist del enunciado — Laboratorio matemático modular (T03)

Leyenda: ✅ cumple · ❌ no está / no cumple · 🟩 **lo tenéis que hacer/rellenar vosotros** (no se puede automatizar) · ➖ opcional no hecho

Estado verificado ejecutando `python pruebas_individuales.py` (OK) y una sesión real del menú.

---

## 0. Situación y planteamiento

| Requisito del enunciado | Estado | Notas |
|---|---|---|
| Aplicación de **consola** que realiza cálculos matemáticos | ✅ | |
| Programa **dividido en funciones** para desarrollar, probar y reutilizar cada operación de forma independiente | ✅ | cada operación es una función de `operaciones.py` con su prueba |
| Proyecto **en pareja** (2 alumnos) | 🟩 | rellenar autores y reparto |

## 1. Objetivo y menú

| # | Requisito | Estado | Dónde |
|---|---|---|---|
| 1 | Calcular área y perímetro de un rectángulo | ✅ | `main.py` opción 1 |
| 2 | Comprobar si un número es par o impar | ✅ | opción 2 |
| 3 | Factorial iterativo | ✅ | opción 3 |
| 4 | Factorial recursivo | ✅ | opción 4 |
| 5 | Mostrar historial | ✅ | opción 5 |
| 6 | Salir | ✅ | opción 6 |
| 7 | Menú con el texto exacto (cabecera `======= LABORATORIO MATEMÁTICO =======` + 6 opciones) | ✅ | `mostrar_menu()` |
| 8 | Aparece `Selecciona una opción:` | ✅ | `main()` |
| 9 | El menú se repite hasta elegir 6 | ✅ | `while True` + `break` |
| 10 | (extra) Línea `7. Ampliaciones voluntarias` tras la 6 | ✅ | desviación mínima, ver nota de la sección 13 |

## 2. Funciones obligatorias (firma y comportamiento)

| # | Función | Estado | Notas |
|---|---|---|---|
| 1 | `mostrar_menu()` sin parámetros ni return | ✅ | en `main.py` |
| 2 | `calcular_area_rectangulo(base, altura)` = base × altura | ✅ | `operaciones.py` |
| 3 | `calcular_perimetro_rectangulo(base, altura)` = 2 × (base + altura) | ✅ | `operaciones.py` |
| 4 | `es_par(numero)` devuelve `True`/`False` con `% 2` | ✅ | `operaciones.py` |
| 5 | `factorial_iterativo(numero)` con `for`/`while`; 5! = 120; 0! = 1 | ✅ | usa `for` |
| 6 | `factorial_recursivo(numero)` con caso base, caso recursivo y llamada a sí misma | ✅ | base `0 → 1` |
| 7 | `registrar_resultado(historial, descripcion)` usa `append()` | ✅ | |
| 8 | `mostrar_historial(historial)`; vacío → `El historial está vacío.` | ✅ | |

## 3. Funcionamiento de las opciones

| Opción | Requisito | Estado |
|---|---|---|
| 1 | Pide base y altura | ✅ |
| 1 | Muestra `Área: 15.00` y `Perímetro: 16.00` (2 decimales) | ✅ |
| 1 | Registra el resultado en el historial | ✅ |
| 1 | Base y altura deben ser > 0 | ✅ (además rechaza `nan` e `inf`) |
| 2 | Pide entero y muestra `El número 8 es par.` / `... 7 es impar.` | ✅ |
| 2 | Registra en el historial | ✅ |
| 3 | Pide entero ≥ 0; muestra `Factorial iterativo de 5: 120`; usa bucle | ✅ |
| 4 | Pide entero ≥ 0; muestra `Factorial recursivo de 5: 120`; función que se llama a sí misma | ✅ |
| 3/4 | Se registran en el historial (el enunciado lo muestra en el ejemplo de la opción 5) | ✅ |
| 5 | Cabecera `========== HISTORIAL ==========` + lista numerada | ✅ |
| 5 | Muestra las operaciones realizadas **durante la ejecución** (solo en memoria, se pierde al salir) | ✅ |
| 1 | Descripción de ejemplo `Rectángulo de base 5 y altura 3: área 15 y perímetro 16` | ✅ (formato casi idéntico: nuestro programa escribe `base 5.00 y altura 3.00: área 15.00 y perímetro 16.00`, con 2 decimales como exige otro requisito) |
| 2 | En el historial el enunciado muestra `El número 8 es par` | ✅ (nosotros añadimos el punto final: `El número 8 es par.`, igual que en la salida por pantalla del propio enunciado) |
| 5 | Historial en una lista `historial = []` | ✅ |
| 6 | Imprime `Programa finalizado.` y `Gracias por utilizar el laboratorio matemático.` y sale del bucle | ✅ |

## 4. Control de errores

| Situación | Estado | Mensaje actual |
|---|---|---|
| Texto donde se espera un número | ✅ | `Error: debes introducir un valor numérico válido del tipo solicitado.` |
| Base o altura ≤ 0 | ✅ | `Error: la base y la altura deben ser números finitos mayores que cero.` |
| Factorial de número negativo | ✅ | `Error: el factorial no está definido para números negativos.` |
| Opción inexistente | ✅ | `Opción no válida. Selecciona una opción del 1 al 7.` (el enunciado dice «1 al 6»; ahora hay opción 7) |
| Historial vacío | ✅ | `El historial está vacío.` |
| (extra) Recursión demasiado profunda | ✅ | `RecursionError` capturado |

## 5. Requisitos obligatorios

| Requisito | Estado | Evidencia |
|---|---|---|
| Al menos 8 funciones definidas por los alumnos | ✅ | 21 funciones en total |
| Funciones con y sin parámetros | ✅ | `mostrar_menu()` sin; el resto con |
| Funciones que devuelven con `return` | ✅ | área, perímetro, `es_par`, factoriales |
| Una función que devuelve `bool` | ✅ | `es_par` |
| Argumentos posicionales | ✅ | `calcular_area_rectangulo(base, altura)` |
| Solución iterativa | ✅ | `factorial_iterativo` |
| Solución recursiva | ✅ | `factorial_recursivo` |
| Caso base correcto | ✅ | `if numero == 0: return 1` |
| Lista para el historial | ✅ | `historial = []` |
| Función que modifica la lista recibida | ✅ | `registrar_resultado` |
| Control de errores con `try-except` | ✅ | `ValueError` y `RecursionError` |
| Nombres descriptivos | ✅ | |
| **Docstring en cada función** | ✅ | *Corregido*: `mostrar_menu` y `main` tenían comentario `#` en vez de docstring |
| Programa principal separado de las funciones | ✅ | `main.py` / `operaciones.py` + `if __name__ == "__main__"` |
| Decimales con dos cifras | ✅ | `:.2f` |
| Comentarios en las partes principales | ✅ | *Mejorado*: añadidos comentarios al `try` y a la validación |
| Casos de prueba documentados | ✅ | `README.md` y `MEMORIA.md` |

## 6. Paso de argumentos (inmutable vs. mutable)

| Requisito | Estado |
|---|---|
| Objeto inmutable (`incrementar(numero)`): la variable original no cambia | ✅ explicado en `README.md` ("Para explicar en clase"); no hay función `incrementar` en el código porque el enunciado la da solo como ejemplo (si queréis demostrarlo en directo, hay que escribirla aparte) |
| Objeto mutable (`registrar_resultado`): la lista sí cambia | ✅ implementado y explicado |
| Cada pareja explica la diferencia en la presentación | 🟩 **ensayadlo los dos** |

## 7. Organización de archivos

| Requisito | Estado | Notas |
|---|---|---|
| `operaciones.py` con las 7 funciones indicadas | ✅ | |
| `main.py` importa `operaciones` (`import operaciones`) | ✅ | |
| `main.py` crea el historial, menú, pide datos, controla errores y llama funciones | ✅ | |
| Llamadas con el formato `operaciones.calcular_area_rectangulo(...)` | ✅ | |
| **Carpeta llamada `laboratorio_matematico/`** con `main.py` y `operaciones.py` | ✅ | carpeta renombrada |

## 8. Organización de la pareja

| Requisito | Estado |
|---|---|
| Alumno 1: área, perímetro, pares, factorial iterativo + primeras pruebas | 🟩 indicar en `MEMORIA.md` quién |
| Alumno 2: factorial recursivo, historial, menú, excepciones + primeras pruebas | 🟩 indicar en `MEMORIA.md` quién |
| Intercambio de partes | 🟩 describirlo |
| Cada integrante revisa el código del compañero | 🟩 |
| Cada integrante propone **al menos una mejora** | 🟩 |
| Participar en la integración / ejecutar los casos de prueba | 🟩 / ✅ (ejecutando el programa) |
| Poder explicar todas las funciones | 🟩 estudiadlo ambos |

## 9. Fases de trabajo

**1. Diseño** (anotar antes de programar)

| Punto a anotar | Estado |
|---|---|
| Funciones necesarias | ✅ `README.md` / `MEMORIA.md` |
| Parámetros de cada función | ✅ |
| Tipo de resultado que devuelve cada una | ✅ |
| Qué funciones modifican datos recibidos | ✅ (`registrar_resultado`, `borrar_historial`) |
| Caso base de la función recursiva | ✅ `0! = 1` |
| Posibles datos incorrectos | ✅ |
| Distribución de las tareas | 🟩 rellenar en `MEMORIA.md` |
| Tabla Función / Parámetros / Retorno / Finalidad | ✅ |

**2. Implementación**

| Requisito | Estado |
|---|---|
| Carpeta `laboratorio_matematico/` con `main.py` y `operaciones.py` | ✅ |
| Implementar y documentar todas las funciones | ✅ |

**3. Pruebas individuales** (antes de crear el menú)

| Assert del enunciado | Estado |
|---|---|
| `calcular_area_rectangulo(5, 3) == 15` | ✅ |
| `calcular_perimetro_rectangulo(5, 3) == 16` | ✅ |
| `es_par(8) is True` | ✅ |
| `es_par(7) is False` | ✅ |
| `factorial_iterativo(5) == 120` | ✅ |
| `factorial_recursivo(5) == 120` | ✅ |

Todos están en `pruebas_individuales.py` (`python pruebas_individuales.py`), junto con más casos de cada función obligatoria. Las funciones funcionan antes de integrarlas: ✅.

**4. Integración** (7 pasos)

| Paso | Estado |
|---|---|
| 1. Importar el módulo `operaciones` | ✅ |
| 2. Crear el menú principal | ✅ |
| 3. Solicitar los datos al usuario | ✅ |
| 4. Llamar a las funciones | ✅ |
| 5. Registrar los resultados | ✅ |
| 6. Añadir el control de errores | ✅ |
| 7. Probar el programa completo | ✅ sesión real del menú; 🟩 capturas de los casos |

**5. Depuración** (proceso a seguir si falla; ya aplicado)

| Paso | Estado |
|---|---|
| Leer el mensaje de error / identificar la función afectada / comprobar argumentos y retorno | ✅ (un test falló por un mensaje inconsistente en la validación del rectángulo) |
| Verificar el caso base de la recursividad | ✅ |
| Usar llamadas de prueba, corregir y repetir todas las pruebas | ✅ `pruebas_individuales.py` OK |

## 10. Casos de prueba obligatorios (12)

Los 12 casos se han probado ejecutando el programa y se demuestran con **capturas** (🟩 pendientes de hacer, apartado 5.3 de `MEMORIA.md`).

| Caso | Operación | Entrada | Esperado | Estado |
|---|---|---|---|---|
| 1 | Área | 5, 3 | 15 | ✅ |
| 2 | Perímetro | 5, 3 | 16 | ✅ |
| 3 | Rectángulo | 0, 3 | Mensaje de error | ✅ |
| 4 | Par/impar | 8 | Par | ✅ |
| 5 | Par/impar | 7 | Impar | ✅ |
| 6 | Factorial iterativo | 0 | 1 | ✅ |
| 7 | Factorial iterativo | 5 | 120 | ✅ |
| 8 | Factorial recursivo | 5 | 120 | ✅ |
| 9 | Factorial | −3 | Mensaje de error | ✅ |
| 10 | Entrada numérica | `cinco` | Control de `ValueError` | ✅ |
| 11 | Historial | sin operaciones | Historial vacío | ✅ |
| 12 | Menú | opción 9 | Opción no válida | ✅ |
| — | Iterativo y recursivo dan el mismo resultado | 0, 1, 5, 10 | iguales | ✅ |

## 11. Entrega

| Entregable | Estado |
|---|---|
| `main.py` | ✅ |
| `operaciones.py` | ✅ |
| Captura del menú funcionando | 🟩 **falta** |
| Captura del historial | 🟩 **falta** |
| Tabla de casos de prueba **con resultados** | ✅ en `MEMORIA.md` (resultados reales) |
| Breve documento con el trabajo realizado por cada integrante | 🟩 **falta rellenar** en `MEMORIA.md` (apartado 6) |
| **Nombres de los autores en ambos archivos** | ✅ `# Autores: Paulo Gomez y Alejandro Sanz` |
| Formato de las 2 primeras líneas de cada archivo: `# Proyecto: Laboratorio matemático modular` y `# Autores: Nombre del alumno 1 y nombre del alumno 2` | ✅ |

## 12. Evaluación (10 puntos)

| Aspecto | Pts | Estado |
|---|---|---|
| Definición y organización de las funciones | 2 | ✅ |
| Parámetros y valores de retorno | 1,5 | ✅ |
| Operaciones matemáticas correctas | 1,5 | ✅ |
| Solución iterativa | 1 | ✅ |
| Solución recursiva y caso base | 1,5 | ✅ |
| Modularización en archivos | 1 | ✅ |
| Pruebas, errores y documentación | 1 | ✅ |
| Explicación y trabajo en pareja | 0,5 | 🟩 depende de vosotros |

## 13. Ampliación voluntaria (todas hechas)

Se accede desde la opción **7. Ampliaciones voluntarias** del menú (submenú 1–9, 0 = volver). Resultados registrados en el historial.

| Ampliación | Estado | Dónde |
|---|---|---|
| Área de un círculo | ✅ | `calcular_area_circulo()` · submenú 1 |
| Máximo común divisor | ✅ | `maximo_comun_divisor()` (Euclides) · submenú 2 |
| Potencia mediante recursividad | ✅ | `potencia_recursiva()` · submenú 3 |
| Conversión Celsius ↔ Fahrenheit | ✅ | `celsius_a_fahrenheit()` / `fahrenheit_a_celsius()` · submenú 4 y 5 |
| Números primos | ✅ | `es_primo()` · submenú 6 |
| Borrar el historial | ✅ | `borrar_historial()` · submenú 7 |
| Guardar el historial en un archivo | ✅ | `guardar_historial()` · submenú 8 (por defecto `historial.txt`) |
| Comparación del resultado iterativo y recursivo | ✅ | `comparar_factoriales()` · submenú 9 |
| Anotaciones de tipo en todas las funciones | ✅ | todas las funciones de `operaciones.py` y `main.py` |

> Nota: el menú principal mantiene las opciones 1–6 exactamente como pide el enunciado; solo se añade la línea `7. Ampliaciones voluntarias` y el mensaje de error pasa a decir «del 1 al 7». Si el profesor quiere el menú literal, basta quitar esa línea y la rama `opcion == "7"` de `main()`.

---

## Lo que os queda para el 10 (resumen)

1. ✅ Autores puestos en `main.py`, `operaciones.py`, `README.md` y `MEMORIA.md`.
2. 🟩 Hacer y pegar las 2 capturas (menú e historial) en `MEMORIA.md`.
3. 🟩 Rellenar el reparto de tareas, intercambio y la mejora propuesta por cada uno en `MEMORIA.md`.
4. ✅ Carpeta renombrada a `laboratorio_matematico/`.
5. 🟩 Hacer las capturas de los casos de prueba (apartado 5.3 de `MEMORIA.md`).
6. 🟩 Ensayar la explicación inmutable/mutable y recursión.
7. ✅ Ampliaciones voluntarias: hechas las 9 (pruébalas antes de la presentación).
