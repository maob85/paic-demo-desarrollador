# paic-demo-desarrollador

Repositorio de demostración del **Gemelo desarrollador** de PAIC. Aquí un Gemelo recibe un requerimiento, lo desarrolla en una rama, abre una solicitud de fusión (PR) y una persona la revisa y la fusiona.

- Todo el contenido es **inventado**: no hay datos reales ni de clientes.
- `main` está protegida: nadie escribe en ella directamente. Todo cambio llega por un PR con la aprobación de una persona distinta de quien lo escribió.
- El Gemelo trabaja en ramas `gemelo/<identificador de la tarea>` y **no puede fusionar**.

Las tareas de la demostración piden tres piezas pequeñas: un saludo en Python, el mismo saludo en TypeScript y una API mínima con `/salud` y `/hola`.

## Saludo en Python

- Ejecutar: `python hola.py Ana --idioma en` (idiomas: `es`, por defecto, y `en`).
- Probar: `python -m unittest`

## Saludo en TypeScript

`src/saludo.ts` exporta `saludar(nombre, idioma = "es")` («Hola, Ana» / «Hello, Ana»). Requiere Node ≥ 22.18.

- Instalar: `npm install` (la única dependencia de desarrollo es `typescript`).
- Compilar: `npm run build` (genera `dist/`, que no se versiona).
- Probar: `npm test` (usa `node:test`; Node ejecuta los `.ts` directamente, sin compilar antes).
