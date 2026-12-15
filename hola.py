"""Saludo por línea de comandos, sin dependencias externas."""

import argparse
import sys

import textos


def saludar(nombre: str, idioma: str = "es") -> str:
    """Devuelve el saludo para `nombre` en `idioma` ("es" o "en")."""
    if idioma not in textos.SALUDOS:
        raise ValueError(
            textos.ERROR_IDIOMA.format(
                idioma=idioma, disponibles=", ".join(textos.SALUDOS)
            )
        )
    if not nombre or not nombre.strip():
        raise ValueError(textos.ERROR_NOMBRE_VACIO)
    return textos.SALUDOS[idioma].format(nombre=nombre.strip())


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=textos.AYUDA_PROGRAMA)
    parser.add_argument("nombre", help=textos.AYUDA_NOMBRE)
    parser.add_argument(
        "--idioma",
        default="es",
        help=textos.AYUDA_IDIOMA.format(disponibles=", ".join(textos.SALUDOS)),
    )
    args = parser.parse_args(argv)
    try:
        print(saludar(args.nombre, args.idioma))
    except ValueError as error:
        print(textos.ERROR_PREFIJO.format(mensaje=error), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
