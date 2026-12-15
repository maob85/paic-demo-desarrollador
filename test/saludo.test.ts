import { test } from "node:test";
import assert from "node:assert/strict";
import { saludar } from "../src/saludo.ts";

test("saluda en español por defecto", () => {
  assert.equal(saludar("Ana"), "Hola, Ana");
});

test("saluda en español", () => {
  assert.equal(saludar("Ana", "es"), "Hola, Ana");
});

test("saluda en inglés", () => {
  assert.equal(saludar("Ana", "en"), "Hello, Ana");
});

test("quita los espacios de alrededor del nombre", () => {
  assert.equal(saludar("  Ana  ", "en"), "Hello, Ana");
});

test("nombre vacío lanza un error claro", () => {
  assert.throws(() => saludar(""), { message: "El nombre no puede estar vacío." });
});

test("nombre de solo espacios lanza un error claro", () => {
  assert.throws(() => saludar("   ", "en"), { message: "El nombre no puede estar vacío." });
});

test("idioma desconocido lanza un error claro", () => {
  assert.throws(() => saludar("Ana", "fr" as never), {
    message: "Idioma desconocido: «fr». Usa uno de estos: es, en.",
  });
});

test("no acepta propiedades heredadas como idioma", () => {
  assert.throws(() => saludar("Ana", "toString" as never), /Idioma desconocido: «toString»/);
});
