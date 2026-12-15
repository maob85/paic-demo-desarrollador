// Textos visibles para la persona usuaria, fuera de la lógica (política de desarrollo, 5.2).
// Son los mismos que usa la versión en Python (textos.json).
export const textos = {
  saludos: {
    es: "¡Hola, {nombre}! Qué alegría verte.",
    en: "Hi, {nombre}! Great to see you.",
  },
  errores: {
    nombreVacio: "El nombre no puede estar vacío.",
    idiomaDesconocido: "Idioma desconocido: «{idioma}». Usa uno de estos: {soportados}.",
  },
} as const;
