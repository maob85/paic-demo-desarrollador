import os
import subprocess
import sys
import unittest

from hola import saludar

DIRECTORIO = os.path.dirname(os.path.abspath(__file__))


def ejecutar(*argumentos):
    """Ejecuta hola.py como lo haría una persona desde la terminal."""
    return subprocess.run(
        [sys.executable, os.path.join(DIRECTORIO, "hola.py"), *argumentos],
        capture_output=True,
        text=True,
        cwd=DIRECTORIO,
    )


class PruebasSaludar(unittest.TestCase):
    def test_espanol_por_defecto(self):
        self.assertEqual(saludar("Ana"), "Hola, Ana")

    def test_espanol_explicito(self):
        self.assertEqual(saludar("Ana", "es"), "Hola, Ana")

    def test_ingles(self):
        self.assertEqual(saludar("Ana", "en"), "Hello, Ana")

    def test_nombre_vacio(self):
        with self.assertRaisesRegex(ValueError, "vacío"):
            saludar("")

    def test_nombre_solo_espacios(self):
        with self.assertRaisesRegex(ValueError, "vacío"):
            saludar("   ")

    def test_idioma_desconocido(self):
        with self.assertRaisesRegex(ValueError, "Idioma desconocido: «fr»"):
            saludar("Ana", "fr")


class PruebasLineaDeComandos(unittest.TestCase):
    def test_ingles(self):
        resultado = ejecutar("Ana", "--idioma", "en")
        self.assertEqual(resultado.returncode, 0)
        self.assertEqual(resultado.stdout, "Hello, Ana\n")

    def test_espanol_por_defecto(self):
        resultado = ejecutar("Ana")
        self.assertEqual(resultado.returncode, 0)
        self.assertEqual(resultado.stdout, "Hola, Ana\n")

    def test_idioma_desconocido_falla(self):
        resultado = ejecutar("Ana", "--idioma", "fr")
        self.assertNotEqual(resultado.returncode, 0)
        self.assertEqual(resultado.stdout, "")
        self.assertIn("Idioma desconocido", resultado.stderr)

    def test_nombre_vacio_falla(self):
        resultado = ejecutar("  ")
        self.assertNotEqual(resultado.returncode, 0)
        self.assertIn("vacío", resultado.stderr)

    def test_sin_nombre_falla(self):
        resultado = ejecutar()
        self.assertNotEqual(resultado.returncode, 0)
        self.assertNotEqual(resultado.stderr, "")


if __name__ == "__main__":
    unittest.main()
