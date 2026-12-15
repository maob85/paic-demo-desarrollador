import json
import threading
import unittest
import urllib.error
import urllib.request

import api

# Sin proxy: el servidor es local y un proxy del entorno (HTTP_PROXY) no debe
# interceptar las peticiones de prueba.
CLIENTE = urllib.request.build_opener(urllib.request.ProxyHandler({}))


class PruebasApi(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Puerto 0: el sistema operativo elige uno libre, así las pruebas no chocan.
        cls.servidor = api.crear_servidor("127.0.0.1", 0)
        cls.hilo = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.hilo.start()
        cls.base = f"http://127.0.0.1:{cls.servidor.server_address[1]}"

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()
        cls.servidor.server_close()
        cls.hilo.join()

    def pedir(self, ruta):
        """Devuelve (código, cuerpo JSON, cabeceras) de un GET, también si es un error."""
        try:
            with CLIENTE.open(self.base + ruta, timeout=5) as respuesta:
                return respuesta.status, json.load(respuesta), respuesta.headers
        except urllib.error.HTTPError as error:
            with error:
                return error.code, json.load(error), error.headers

    def test_salud(self):
        codigo, cuerpo, cabeceras = self.pedir("/salud")
        self.assertEqual(codigo, 200)
        self.assertEqual(cuerpo, {"estado": "ok"})
        self.assertIn("application/json", cabeceras["Content-Type"])

    def test_hola_ingles(self):
        codigo, cuerpo, _ = self.pedir("/hola?nombre=Ana&idioma=en")
        self.assertEqual(codigo, 200)
        self.assertEqual(cuerpo, {"mensaje": "Hello, Ana"})

    def test_hola_espanol_por_defecto(self):
        codigo, cuerpo, _ = self.pedir("/hola?nombre=Ana")
        self.assertEqual(codigo, 200)
        self.assertEqual(cuerpo, {"mensaje": "Hola, Ana"})

    def test_hola_sin_nombre(self):
        codigo, cuerpo, _ = self.pedir("/hola?idioma=en")
        self.assertEqual(codigo, 400)
        self.assertEqual(cuerpo, {"error": api.textos.ERROR_FALTA_NOMBRE})

    def test_hola_nombre_vacio(self):
        codigo, cuerpo, _ = self.pedir("/hola?nombre=%20%20")
        self.assertEqual(codigo, 400)
        self.assertIn("vacío", cuerpo["error"])

    def test_hola_idioma_desconocido(self):
        codigo, cuerpo, _ = self.pedir("/hola?nombre=Ana&idioma=fr")
        self.assertEqual(codigo, 400)
        self.assertIn("Idioma desconocido: «fr»", cuerpo["error"])

    def test_ruta_desconocida(self):
        codigo, cuerpo, _ = self.pedir("/nada")
        self.assertEqual(codigo, 404)
        self.assertIn("error", cuerpo)


class PruebasPuerto(unittest.TestCase):
    def test_por_defecto(self):
        self.assertEqual(api.leer_puerto({}), 8080)

    def test_desde_variable(self):
        self.assertEqual(api.leer_puerto({"PUERTO": "9000"}), 9000)

    def test_valor_no_valido(self):
        for valor in ("abc", "0", "70000"):
            with self.subTest(valor=valor), self.assertRaises(ValueError):
                api.leer_puerto({"PUERTO": valor})


if __name__ == "__main__":
    unittest.main()
