"""Pruebas de la lógica de la calculadora.

Ejecutar desde la raíz del proyecto:
    python -m unittest discover -s tests -v
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from calculadora import (  # noqa: E402
    calcular,
    convertir_numero,
    dividir,
    formatear_numero,
    multiplicar,
    restar,
    sumar,
)


class PruebasFuncionales(unittest.TestCase):
    def test_sumar(self):
        self.assertEqual(sumar(2, 3), 5)

    def test_restar(self):
        self.assertEqual(restar(2, 3), -1)

    def test_multiplicar(self):
        self.assertEqual(multiplicar(4, 2.5), 10)

    def test_dividir(self):
        self.assertEqual(dividir(10, 4), 2.5)

    def test_calcular_por_nombre(self):
        self.assertEqual(calcular("sumar", 1, 2), 3)
        self.assertEqual(calcular("dividir", 9, 3), 3)


class PruebasDeValidacion(unittest.TestCase):
    def test_division_entre_cero(self):
        with self.assertRaises(ZeroDivisionError):
            calcular("dividir", 10, 0)

    def test_campo_vacio(self):
        with self.assertRaises(ValueError) as ctx:
            convertir_numero("   ", "primer número")
        self.assertIn("vacío", str(ctx.exception))

    def test_texto_no_numerico(self):
        with self.assertRaises(ValueError) as ctx:
            convertir_numero("abc", "segundo número")
        self.assertIn("no es un número válido", str(ctx.exception))

    def test_rechaza_nan_e_inf(self):
        for texto in ("nan", "inf", "-inf", "infinity"):
            with self.subTest(texto=texto):
                with self.assertRaises(ValueError):
                    convertir_numero(texto)

    def test_acepta_coma_decimal(self):
        self.assertEqual(convertir_numero("1,5"), 1.5)

    def test_acepta_negativos_y_espacios(self):
        self.assertEqual(convertir_numero("  -2.5 "), -2.5)

    def test_desbordamiento(self):
        with self.assertRaises(OverflowError):
            calcular("multiplicar", 1e308, 10)


class PruebasDeFormato(unittest.TestCase):
    def test_entero_sin_decimales(self):
        self.assertEqual(formatear_numero(5.0), "5")

    def test_suma_flotante(self):
        self.assertEqual(formatear_numero(0.1 + 0.2), "0.3")

    def test_resultado_muy_pequeno_no_se_pierde(self):
        self.assertEqual(formatear_numero(1 / 3000000), "3.33333e-07")

    def test_decimales_recortados(self):
        self.assertEqual(formatear_numero(2 / 3), "0.666667")


if __name__ == "__main__":
    unittest.main()