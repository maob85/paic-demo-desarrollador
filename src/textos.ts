// Textos que ve la persona usuaria. Están aquí, y no en el código,
// por la política de desarrollo (apartado 5.2).

export const SALUDOS = {
  es: "Hola, {nombre}",
  en: "Hello, {nombre}",
} as const;

export type Idioma = keyof typeof SALUDOS;

export const ERROR_IDIOMA = "Idioma desconocido: «{idioma}». Usa uno de estos: {disponibles}.";
export const ERROR_NOMBRE_VACIO = "El nombre no puede estar vacío.";
