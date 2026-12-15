import { test } from "node:test";
import assert from "node:assert/strict";

import { saludar, type Idioma } from "../src/saludo.ts";

test("saluda en español por defecto", () => {
  assert.equal(saludar("Ana"), "Hola, Ana");
});

test("saluda en español si se pide", () => {
  assert.equal(saludar("Ana", "es"), "Hola, Ana");
});

test("saluda en inglés", () => {
  assert.equal(saludar("Ana", "en"), "Hello, Ana");
});

test("quita los espacios de alrededor del nombre", () => {
  assert.equal(saludar("  Ana  "), "Hola, Ana");
});

test("el nombre vacío lanza un error claro", () => {
  assert.throws(() => saludar(""), { message: "El nombre no puede estar vacío." });
});

test("un nombre de solo espacios cuenta como vacío", () => {
  assert.throws(() => saludar("   ", "en"), { message: "El nombre no puede estar vacío." });
});

test("el idioma desconocido lanza un error claro", () => {
  // Simula una llamada desde JavaScript, donde el tipo no protege.
  assert.throws(() => saludar("Ana", "fr" as Idioma), {
    message: "Idioma desconocido: «fr». Usa uno de estos: es, en.",
  });
});

test("una propiedad heredada no cuenta como idioma", () => {
  assert.throws(() => saludar("Ana", "toString" as Idioma), /Idioma desconocido/);
});
