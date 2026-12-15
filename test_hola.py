import subprocess
import sys
import unittest
from pathlib import Path

from hola import saludar

HOLA = Path(__file__).with_name("hola.py")


def ejecutar(*args):
    return subprocess.run(
        [sys.executable, str(HOLA), *args], capture_output=True, text=True
    )


class PruebasSaludar(unittest.TestCase):
    def test_espanol_por_defecto(self):
        self.assertEqual(saludar("Ana"), "¡Hola, Ana! Qué alegría verte.")

    def test_espanol_explicito(self):
        self.assertEqual(saludar("Ana", "es"), "¡Hola, Ana! Qué alegría verte.")

    def test_ingles(self):
        self.assertEqual(saludar("Ana", "en"), "Hi, Ana! Great to see you.")

    def test_nombre_vacio(self):
        for nombre in ("", "   ", "\t\n"):
            with self.subTest(nombre=repr(nombre)):
                with self.assertRaisesRegex(ValueError, "vacío"):
                    saludar(nombre)

    def test_idioma_desconocido(self):
        with self.assertRaisesRegex(ValueError, "Idioma desconocido: «fr»"):
            saludar("Ana", "fr")


class PruebasLineaDeComandos(unittest.TestCase):
    def test_ingles(self):
        r = ejecutar("Ana", "--idioma", "en")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout, "Hi, Ana! Great to see you.\n")

    def test_espanol_por_defecto(self):
        r = ejecutar("Ana")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout, "¡Hola, Ana! Qué alegría verte.\n")

    def test_idioma_desconocido_falla(self):
        r = ejecutar("Ana", "--idioma", "fr")
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout, "")
        self.assertIn("Idioma desconocido", r.stderr)

    def test_nombre_vacio_falla(self):
        r = ejecutar("  ")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("vacío", r.stderr)

    def test_sin_nombre_falla(self):
        r = ejecutar()
        self.assertNotEqual(r.returncode, 0)
        self.assertTrue(r.stderr)


if __name__ == "__main__":
    unittest.main()
