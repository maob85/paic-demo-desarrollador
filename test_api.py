import json
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import ProxyHandler, build_opener

from api import PUERTO_POR_DEFECTO, crear_servidor, puerto_desde_entorno

# Sin proxy: si el entorno define HTTP_PROXY, urllib lo usaría incluso para
# 127.0.0.1 y la petición no llegaría al servidor de la prueba.
_abrir = build_opener(ProxyHandler({})).open


class PruebasApi(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Puerto 0: el sistema asigna uno libre, así las pruebas no chocan con nada.
        cls.servidor = crear_servidor(0, host="127.0.0.1")
        cls.base = f"http://127.0.0.1:{cls.servidor.server_address[1]}"
        cls.hilo = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.hilo.start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()
        cls.servidor.server_close()
        cls.hilo.join()

    def pedir(self, ruta):
        """Devuelve (código, cuerpo JSON) también para respuestas de error."""
        try:
            with _abrir(self.base + ruta, timeout=5) as respuesta:
                return respuesta.status, json.loads(respuesta.read())
        except HTTPError as error:
            with error:
                return error.code, json.loads(error.read())

    def test_salud(self):
        self.assertEqual(self.pedir("/salud"), (200, {"estado": "ok"}))

    def test_hola_ingles(self):
        self.assertEqual(
            self.pedir("/hola?nombre=Ana&idioma=en"), (200, {"mensaje": "Hi, Ana! Great to see you."})
        )

    def test_hola_espanol_por_defecto(self):
        self.assertEqual(self.pedir("/hola?nombre=Ana"), (200, {"mensaje": "¡Hola, Ana! Qué alegría verte."}))

    def test_hola_sin_nombre(self):
        codigo, cuerpo = self.pedir("/hola?idioma=en")
        self.assertEqual(codigo, 400)
        self.assertIn("nombre", cuerpo["error"])

    def test_hola_nombre_vacio(self):
        codigo, cuerpo = self.pedir("/hola?nombre=")
        self.assertEqual(codigo, 400)
        self.assertIn("nombre", cuerpo["error"])

    def test_hola_idioma_desconocido(self):
        codigo, cuerpo = self.pedir("/hola?nombre=Ana&idioma=fr")
        self.assertEqual(codigo, 400)
        self.assertIn("fr", cuerpo["error"])

    def test_ruta_desconocida(self):
        codigo, cuerpo = self.pedir("/otra")
        self.assertEqual(codigo, 404)
        self.assertIn("error", cuerpo)


class PruebasPuerto(unittest.TestCase):
    def test_por_defecto(self):
        self.assertEqual(puerto_desde_entorno({}), PUERTO_POR_DEFECTO)
        self.assertEqual(PUERTO_POR_DEFECTO, 8080)

    def test_desde_variable(self):
        self.assertEqual(puerto_desde_entorno({"PUERTO": "9000"}), 9000)

    def test_invalido(self):
        for valor in ("abc", "0", "70000", "-1"):
            with self.subTest(valor=valor):
                with self.assertRaises(ValueError):
                    puerto_desde_entorno({"PUERTO": valor})


if __name__ == "__main__":
    unittest.main()
