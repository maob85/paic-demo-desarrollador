# paic-demo-desarrollador

Repositorio de demostración del **Gemelo desarrollador** de PAIC. Aquí un Gemelo recibe un requerimiento, lo desarrolla en una rama, abre una solicitud de fusión (PR) y una persona la revisa y la fusiona.

- Todo el contenido es **inventado**: no hay datos reales ni de clientes.
- `main` está protegida: nadie escribe en ella directamente. Todo cambio llega por un PR con la aprobación de una persona distinta de quien lo escribió.
- El Gemelo trabaja en ramas `gemelo/<identificador de la tarea>` y **no puede fusionar**.

Las tareas de la demostración piden tres piezas pequeñas: un saludo en Python, el mismo saludo en TypeScript y una API mínima con `/salud` y `/hola`.

## Saludo en Python

- Ejecutarlo: `python hola.py Ana --idioma en` (idiomas: `es`, por defecto, y `en`).
- Probarlo: `python -m unittest`.

## Saludo en TypeScript

La función `saludar(nombre, idioma = "es")` está en `src/saludo.ts` y los textos, en `src/textos.ts`. Hace falta Node.js 22.18 o posterior.

- Instalar la dependencia de desarrollo (`typescript`): `npm install`.
- Compilar: `npm run build`. El resultado va a `dist/`, que no se versiona.
- Probar: `npm test`. Las pruebas usan `node:test` y Node las ejecuta directamente desde `test/*.test.ts`, sin compilar antes.
