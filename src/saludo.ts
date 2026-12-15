import { textos } from "./textos.ts";

export type Idioma = keyof typeof textos.saludos;

export const IDIOMAS = Object.keys(textos.saludos) as Idioma[];

/** Devuelve el saludo para `nombre` en `idioma` ("es" por defecto, o "en"). */
export function saludar(nombre: string, idioma: Idioma = "es"): string {
  // El tipo no protege a quien llama desde JavaScript: se comprueba también en ejecución.
  // Object.hasOwn evita aceptar propiedades heredadas como "toString".
  if (!Object.hasOwn(textos.saludos, idioma)) {
    throw new Error(
      textos.errores.idiomaDesconocido
        .replace("{idioma}", String(idioma))
        .replace("{soportados}", IDIOMAS.join(", ")),
    );
  }
  const limpio = typeof nombre === "string" ? nombre.trim() : "";
  if (limpio === "") {
    throw new Error(textos.errores.nombreVacio);
  }
  return textos.saludos[idioma].replace("{nombre}", limpio);
}
