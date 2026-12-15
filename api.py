"""API HTTP mínima con /salud y /hola, solo con la biblioteca estándar.

Reutiliza `saludar` de hola.py, así el saludo y sus errores se definen en un
único sitio. Los textos visibles están en textos.json (política de desarrollo,
apartado 5.2).
"""

import json
import os
import sys
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from hola import saludar

_TEXTOS = json.loads((Path(__file__).with_name("textos.json")).read_text(encoding="utf-8"))["api"]
PUERTO_POR_DEFECTO = 8080


def puerto_desde_entorno(entorno=None) -> int:
    """Lee el puerto de la variable PUERTO (8080 si no está definida)."""
    entorno = os.environ if entorno is None else entorno
    valor = entorno.get("PUERTO", "").strip()
    if not valor:
        return PUERTO_POR_DEFECTO
    if not valor.isdigit() or not 1 <= int(valor) <= 65535:
        raise ValueError(_TEXTOS["puerto_invalido"].format(valor=valor))
    return int(valor)


class Manejador(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == "/salud":
            self._responder(HTTPStatus.OK, {"estado": "ok"})
        elif url.path == "/hola":
            self._hola(parse_qs(url.query))
        else:
            self._responder(
                HTTPStatus.NOT_FOUND,
                {"error": _TEXTOS["ruta_desconocida"].format(ruta=url.path)},
            )

    def _hola(self, parametros):
        if "nombre" not in parametros:
            self._responder(HTTPStatus.BAD_REQUEST, {"error": _TEXTOS["falta_nombre"]})
            return
        nombre = parametros["nombre"][0]
        idioma = parametros.get("idioma", ["es"])[0]
        try:
            mensaje = saludar(nombre, idioma)
        except ValueError as error:
            # saludar ya trae un mensaje claro para nombre vacío o idioma desconocido.
            self._responder(HTTPStatus.BAD_REQUEST, {"error": str(error)})
            return
        self._responder(HTTPStatus.OK, {"mensaje": mensaje})

    def _responder(self, estado, cuerpo):
        datos = json.dumps(cuerpo, ensure_ascii=False).encode("utf-8")
        self.send_response(estado)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(datos)))
        self.end_headers()
        self.wfile.write(datos)


def crear_servidor(puerto: int, host: str = "0.0.0.0") -> ThreadingHTTPServer:
    return ThreadingHTTPServer((host, puerto), Manejador)


def main() -> int:
    try:
        puerto = puerto_desde_entorno()
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1
    servidor = crear_servidor(puerto)
    print(_TEXTOS["escuchando"].format(puerto=puerto), flush=True)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        servidor.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
