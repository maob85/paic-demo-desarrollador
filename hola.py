"""Saludo por línea de comandos, sin dependencias externas.

Los textos visibles están en textos.json (política de desarrollo, apartado 5.2).
"""

import argparse
import json
import sys
from pathlib import Path

_TEXTOS = json.loads((Path(__file__).with_name("textos.json")).read_text(encoding="utf-8"))
IDIOMAS = tuple(_TEXTOS["saludos"])


def saludar(nombre: str, idioma: str = "es") -> str:
    """Devuelve el saludo para `nombre` en `idioma` ("es" o "en")."""
    if idioma not in _TEXTOS["saludos"]:
        raise ValueError(
            _TEXTOS["errores"]["idioma_desconocido"].format(
                idioma=idioma, soportados=", ".join(IDIOMAS)
            )
        )
    if not nombre or not nombre.strip():
        raise ValueError(_TEXTOS["errores"]["nombre_vacio"])
    return _TEXTOS["saludos"][idioma].format(nombre=nombre.strip())


def main(argv=None) -> int:
    cli = _TEXTOS["cli"]
    parser = argparse.ArgumentParser(description=cli["descripcion"])
    parser.add_argument("nombre", help=cli["ayuda_nombre"])
    parser.add_argument("--idioma", default="es", help=cli["ayuda_idioma"])
    args = parser.parse_args(argv)
    try:
        print(saludar(args.nombre, args.idioma))
    except ValueError as error:
        print(cli["error"].format(mensaje=error), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
