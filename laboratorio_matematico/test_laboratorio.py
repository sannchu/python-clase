"""Pruebas de las operaciones y del menú del laboratorio."""
import contextlib
import io
import os
import tempfile
import unittest
from unittest.mock import patch

import main
import operaciones


class PruebasLaboratorio(unittest.TestCase):
    def test_rectangulo(self):
        self.assertEqual(operaciones.calcular_area_rectangulo(5, 3), 15)
        self.assertEqual(operaciones.calcular_perimetro_rectangulo(5, 3), 16)
        self.assertAlmostEqual(operaciones.calcular_area_rectangulo(2.5, 1.2), 3)
        self.assertAlmostEqual(operaciones.calcular_perimetro_rectangulo(2.5, 1.2), 7.4)

    def test_paridad(self):
        self.assertIs(operaciones.es_par(8), True)
        self.assertIs(operaciones.es_par(7), False)
        self.assertIs(operaciones.es_par(0), True)
        self.assertIs(operaciones.es_par(-3), False)

    def test_factoriales(self):
        for numero in (0, 1, 5, 10):
            self.assertEqual(operaciones.factorial_iterativo(numero), operaciones.factorial_recursivo(numero))
        self.assertEqual(operaciones.factorial_iterativo(0), 1)
        self.assertEqual(operaciones.factorial_iterativo(5), 120)
        self.assertEqual(operaciones.factorial_recursivo(5), 120)
        for funcion in (operaciones.factorial_iterativo, operaciones.factorial_recursivo):
            with self.assertRaises(ValueError):
                funcion(-3)

    def test_historial(self):
        historial = []
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            operaciones.mostrar_historial(historial)
        self.assertIn("El historial está vacío.", salida.getvalue())
        operaciones.registrar_resultado(historial, "Resultado de prueba")
        self.assertEqual(historial, ["Resultado de prueba"])
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            operaciones.mostrar_historial(historial)
        self.assertIn("1. Resultado de prueba", salida.getvalue())

    def test_menu_e_integracion(self):
        entradas = ["5", "9", "1", "0", "3", "1", "cinco", "1", "2.5", "1.2", "2", "8", "2", "7", "3", "0", "4", "5", "3", "-3", "5", "6"]
        salida = io.StringIO()
        with patch("builtins.input", side_effect=entradas), contextlib.redirect_stdout(salida):
            main.main()
        texto = salida.getvalue()
        for esperado in ("El historial está vacío.", "Opción no válida", "deben ser números finitos mayores que cero", "valor numérico válido", "Área: 3.00", "Perímetro: 7.40", "El número 8 es par.", "El número 7 es impar.", "Factorial iterativo de 0: 1", "Factorial recursivo de 5: 120", "factorial no está definido", "1. Rectángulo", "Programa finalizado."):
            self.assertIn(esperado, texto)


class PruebasAmpliaciones(unittest.TestCase):
    def test_circulo_mcd_potencia(self):
        self.assertAlmostEqual(operaciones.calcular_area_circulo(1), 3.14159265, places=6)
        self.assertEqual(operaciones.maximo_comun_divisor(12, 18), 6)
        self.assertEqual(operaciones.maximo_comun_divisor(-12, 0), 12)
        self.assertEqual(operaciones.potencia_recursiva(2, 10), 1024)
        self.assertEqual(operaciones.potencia_recursiva(5, 0), 1)
        for llamada in (lambda: operaciones.calcular_area_circulo(0),
                        lambda: operaciones.maximo_comun_divisor(0, 0),
                        lambda: operaciones.potencia_recursiva(2, -1)):
            with self.assertRaises(ValueError):
                llamada()

    def test_temperaturas_y_primos(self):
        self.assertAlmostEqual(operaciones.celsius_a_fahrenheit(100), 212)
        self.assertAlmostEqual(operaciones.fahrenheit_a_celsius(32), 0)
        self.assertAlmostEqual(operaciones.fahrenheit_a_celsius(operaciones.celsius_a_fahrenheit(37)), 37)
        for primo in (2, 3, 13, 97):
            self.assertIs(operaciones.es_primo(primo), True)
        for no_primo in (-5, 0, 1, 4, 100):
            self.assertIs(operaciones.es_primo(no_primo), False)

    def test_historial_borrar_guardar_y_comparar(self):
        historial = ["uno", "dos"]
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = os.path.join(carpeta, "h.txt")
            operaciones.guardar_historial(historial, ruta)
            with open(ruta, encoding="utf-8") as archivo:
                self.assertEqual(archivo.read(), "1. uno\n2. dos\n")
        operaciones.borrar_historial(historial)
        self.assertEqual(historial, [])
        self.assertIs(operaciones.comparar_factoriales(7), True)

    def test_submenu_ampliaciones(self):
        entradas = ["7", "1", "2", "2", "12", "18", "3", "2", "10", "4", "100", "5", "212",
                    "6", "13", "9", "5", "9", "-1", "x", "1", "cinco", "0",
                    "5", "7", "7", "0", "5", "6"]
        salida = io.StringIO()
        with patch("builtins.input", side_effect=entradas), contextlib.redirect_stdout(salida):
            main.main()
        texto = salida.getvalue()
        for esperado in ("Círculo de radio 2.00: área 12.57", "MCD de 12 y 18: 6",
                         "= 1024.00", "100.00 °C = 212.00 °F", "212.00 °F = 100.00 °C",
                         "El número 13 es primo.", "ambos métodos coinciden",
                         "factorial no está definido", "Opción no válida", "valor no válido",
                         "Historial borrado.", "El historial está vacío."):
            self.assertIn(esperado, texto)


if __name__ == "__main__":
    unittest.main()
