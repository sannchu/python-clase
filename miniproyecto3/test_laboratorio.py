"""Pruebas de las operaciones y del menú del laboratorio."""
import contextlib
import io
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


if __name__ == "__main__":
    unittest.main()
