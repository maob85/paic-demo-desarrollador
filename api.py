"""API HTTP mínima con /salud y /hola, solo con la biblioteca estándar."""

import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

import textos
from hola import saludar

PUERTO_POR_DEFECTO = 8080


class Manejador(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == "/salud":
            self.responder(200, {"estado": "ok"})
        elif url.path == "/hola":
            self.hola(parse_qs(url.query))
        else:
            self.responder(404, {"error": textos.ERROR_RUTA.format(ruta=url.path)})

    def hola(self, parametros):
        if "nombre" not in parametros:
            self.responder(400, {"error": textos.ERROR_FALTA_NOMBRE})
            return
        idioma = parametros.get("idioma", ["es"])[0]
        try:
            mensaje = saludar(parametros["nombre"][0], idioma)
        except ValueError as error:
            # saludar ya trae un mensaje claro (idioma desconocido o nombre vacío).
            self.responder(400, {"error": str(error)})
            return
        self.responder(200, {"mensaje": mensaje})

    def responder(self, codigo, cuerpo):
        datos = json.dumps(cuerpo, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(datos)))
        self.end_headers()
        self.wfile.write(datos)


def leer_puerto(entorno=os.environ):
    valor = entorno.get("PUERTO", str(PUERTO_POR_DEFECTO))
    try:
        puerto = int(valor)
    except ValueError:
        puerto = 0
    if not 1 <= puerto <= 65535:
        raise ValueError(textos.ERROR_PUERTO.format(valor=valor))
    return puerto


def crear_servidor(host, puerto):
    return ThreadingHTTPServer((host, puerto), Manejador)


def main():
    try:
        puerto = leer_puerto()
    except ValueError as error:
        print(textos.ERROR_PREFIJO.format(mensaje=error), file=sys.stderr)
        return 1
    # 0.0.0.0 para que el servicio sea accesible desde fuera del contenedor.
    servidor = crear_servidor("0.0.0.0", puerto)
    print(textos.SERVIDOR_ESCUCHANDO.format(puerto=puerto), flush=True)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        servidor.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
