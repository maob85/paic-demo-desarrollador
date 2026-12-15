import { ERROR_IDIOMA, ERROR_NOMBRE_VACIO, SALUDOS, type Idioma } from "./textos.ts";

export type { Idioma };

/**
 * Devuelve el saludo para `nombre` en `idioma` ("es" o "en").
 *
 * Lanza un `Error` si el nombre está vacío (o solo tiene espacios) o si el
 * idioma no está entre los disponibles. Se comprueba también en ejecución
 * porque quien llama desde JavaScript puede pasar cualquier cadena.
 */
export function saludar(nombre: string, idioma: Idioma = "es"): string {
  if (!Object.hasOwn(SALUDOS, idioma)) {
    throw new Error(
      ERROR_IDIOMA.replace("{idioma}", String(idioma)).replace(
        "{disponibles}",
        Object.keys(SALUDOS).join(", "),
      ),
    );
  }
  const limpio = typeof nombre === "string" ? nombre.trim() : "";
  if (limpio === "") {
    throw new Error(ERROR_NOMBRE_VACIO);
  }
  return SALUDOS[idioma].replace("{nombre}", limpio);
}
