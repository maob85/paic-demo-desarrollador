"""Textos que ve la persona usuaria.

Están aquí, y no en el código, por la política de desarrollo (apartado 5.2).
"""

SALUDOS = {
    "es": "Hola, {nombre}",
    "en": "Hello, {nombre}",
}

ERROR_IDIOMA = "Idioma desconocido: «{idioma}». Usa uno de estos: {disponibles}."
ERROR_NOMBRE_VACIO = "El nombre no puede estar vacío."
ERROR_PREFIJO = "Error: {mensaje}"

AYUDA_PROGRAMA = "Imprime un saludo."
AYUDA_NOMBRE = "nombre de la persona a la que se saluda"
AYUDA_IDIOMA = "idioma del saludo: {disponibles} (por defecto, es)"

# API HTTP (api.py)
ERROR_FALTA_NOMBRE = "Falta el parámetro «nombre». Ejemplo: /hola?nombre=Ana&idioma=es"
ERROR_RUTA = "Ruta no encontrada: «{ruta}». Rutas disponibles: /salud, /hola."
ERROR_PUERTO = "PUERTO no válido: «{valor}». Debe ser un número entre 1 y 65535."
SERVIDOR_ESCUCHANDO = "Escuchando en el puerto {puerto}."
