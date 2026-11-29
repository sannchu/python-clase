# Proyecto: Laboratorio matemático modular
# Autores: Paulo Gomez y Alejandro Sanz
"""Fase 3 del enunciado: pruebas individuales de las funciones obligatorias con assert.

Ejecutar con:  python pruebas_individuales.py
Si todo es correcto imprime el mensaje final; si alguna prueba falla, Python
se detiene con un AssertionError que indica la línea.
"""

import contextlib
import io
import os
import tempfile

from main import mostrar_menu
from operaciones import (
    borrar_historial,
    calcular_area_circulo,
    celsius_a_fahrenheit,
    comparar_factoriales,
    es_primo,
    fahrenheit_a_celsius,
    guardar_historial,
    maximo_comun_divisor,
    potencia_recursiva,
    calcular_area_rectangulo,
    calcular_perimetro_rectangulo,
    es_par,
    factorial_iterativo,
    factorial_recursivo,
    mostrar_historial,
    registrar_resultado,
)

# calcular_area_rectangulo
assert calcular_area_rectangulo(5, 3) == 15
assert calcular_area_rectangulo(1, 1) == 1
assert calcular_area_rectangulo(2.5, 4) == 10
assert calcular_area_rectangulo(10, 0.5) == 5

# calcular_perimetro_rectangulo
assert calcular_perimetro_rectangulo(5, 3) == 16
assert calcular_perimetro_rectangulo(1, 1) == 4
assert calcular_perimetro_rectangulo(2.5, 4) == 13
assert calcular_perimetro_rectangulo(10, 0.5) == 21

# es_par
assert es_par(8) is True
assert es_par(7) is False
assert es_par(0) is True
assert es_par(-4) is True
assert es_par(-3) is False

# factorial_iterativo
assert factorial_iterativo(0) == 1
assert factorial_iterativo(1) == 1
assert factorial_iterativo(5) == 120
assert factorial_iterativo(10) == 3628800

# factorial_recursivo
assert factorial_recursivo(0) == 1
assert factorial_recursivo(1) == 1
assert factorial_recursivo(5) == 120
assert factorial_recursivo(10) == 3628800

# Los dos factoriales deben dar el mismo resultado para la misma entrada
assert factorial_iterativo(7) == factorial_recursivo(7)

# registrar_resultado: modifica la lista recibida y no devuelve nada
historial = []
assert registrar_resultado(historial, "Rectángulo de base 5 y altura 3: área 15 y perímetro 16") is None
assert historial == ["Rectángulo de base 5 y altura 3: área 15 y perímetro 16"]
registrar_resultado(historial, "El número 8 es par")
assert len(historial) == 2
assert historial[1] == "El número 8 es par"

# mostrar_historial: con la lista vacía avisa; con datos los numera
salida = io.StringIO()
with contextlib.redirect_stdout(salida):
    mostrar_historial([])
assert "El historial está vacío." in salida.getvalue()

salida = io.StringIO()
with contextlib.redirect_stdout(salida):
    mostrar_historial(["Factorial iterativo de 5: 120", "Factorial recursivo de 5: 120"])
assert "1. Factorial iterativo de 5: 120" in salida.getvalue()
assert "2. Factorial recursivo de 5: 120" in salida.getvalue()

# mostrar_menu: no devuelve nada y muestra las 6 opciones obligatorias
salida = io.StringIO()
with contextlib.redirect_stdout(salida):
    resultado_menu = mostrar_menu()
assert resultado_menu is None
assert "======= LABORATORIO MATEMÁTICO =======" in salida.getvalue()
assert "1. Área y perímetro de un rectángulo" in salida.getvalue()
assert "6. Salir" in salida.getvalue()

# ------------------ Ampliaciones voluntarias del enunciado ------------------

# calcular_area_circulo (los decimales se comparan redondeando)
assert round(calcular_area_circulo(1), 4) == 3.1416
assert round(calcular_area_circulo(2), 2) == 12.57
assert round(calcular_area_circulo(0.5), 4) == 0.7854

# maximo_comun_divisor
assert maximo_comun_divisor(12, 18) == 6
assert maximo_comun_divisor(7, 13) == 1
assert maximo_comun_divisor(0, 5) == 5
assert maximo_comun_divisor(-12, 18) == 6

# potencia_recursiva
assert potencia_recursiva(2, 10) == 1024
assert potencia_recursiva(5, 0) == 1
assert potencia_recursiva(3, 1) == 3
assert potencia_recursiva(2.5, 2) == 6.25

# celsius_a_fahrenheit y fahrenheit_a_celsius
assert celsius_a_fahrenheit(0) == 32
assert celsius_a_fahrenheit(100) == 212
assert fahrenheit_a_celsius(32) == 0
assert fahrenheit_a_celsius(212) == 100
assert round(fahrenheit_a_celsius(celsius_a_fahrenheit(37)), 6) == 37

# es_primo
assert es_primo(2) is True
assert es_primo(13) is True
assert es_primo(97) is True
assert es_primo(1) is False
assert es_primo(0) is False
assert es_primo(-7) is False
assert es_primo(100) is False

# borrar_historial: vacía la misma lista recibida
historial_a_borrar = ["uno", "dos"]
assert borrar_historial(historial_a_borrar) is None
assert historial_a_borrar == []

# guardar_historial: escribe una línea numerada por operación
with tempfile.TemporaryDirectory() as carpeta:
    ruta = os.path.join(carpeta, "historial.txt")
    guardar_historial(["Factorial iterativo de 5: 120", "El número 7 es impar."], ruta)
    with open(ruta, encoding="utf-8") as archivo:
        contenido = archivo.read()
assert contenido == "1. Factorial iterativo de 5: 120\n2. El número 7 es impar.\n"

# comparar_factoriales: iterativo y recursivo coinciden
assert comparar_factoriales(0) is True
assert comparar_factoriales(5) is True
assert comparar_factoriales(10) is True

print("Todas las pruebas individuales han pasado correctamente.")
