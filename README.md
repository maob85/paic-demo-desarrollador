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

`src/saludo.ts` exporta `saludar(nombre, idioma = "es")` («¡Hola, Ana! Qué alegría verte.» / «Hi, Ana! Great to see you.»). Requiere Node ≥ 22.18.

- Instalar: `npm install` (la única dependencia de desarrollo es `typescript`).
- Compilar: `npm run build` (genera `dist/`, que no se versiona).
- Probar: `npm test` (usa `node:test`; Node ejecuta los `.ts` directamente, sin compilar antes).

## API mínima (`api.py`)

Servicio HTTP en Python, solo con la biblioteca estándar. Usa `saludar` de `hola.py`.

| Petición | Respuesta |
| --- | --- |
| `GET /salud` | 200 `{"estado": "ok"}` |
| `GET /hola?nombre=Ana&idioma=en` | 200 `{"mensaje": "Hi, Ana! Great to see you."}` (`idioma` es opcional; por defecto, `es`) |
| `GET /hola` sin `nombre`, con `nombre` vacío o con un idioma desconocido | 400 `{"error": "…"}`, con el motivo |
| Cualquier otra ruta | 404 `{"error": "…"}` |

- Ejecutar: `python api.py` (puerto 8080) o `PUERTO=9000 python api.py`.
- Probar a mano: `curl "http://localhost:8080/hola?nombre=Ana&idioma=en"`
- Pruebas: `python -m unittest` (levantan el servidor en un puerto libre que elige el sistema).

### Contenedor

El `Dockerfile` parte de `python:3.12-slim`, copia solo `hola.py`, `api.py` y `textos.json`, y ejecuta el servicio con un usuario sin privilegios (`servicio`). Su `HEALTHCHECK` consulta `/salud` cada 30 s, en el mismo `PUERTO` que usa el servicio.

```sh
docker build -t paic-demo-api .
docker run --rm -p 8080:8080 paic-demo-api
docker inspect --format '{{.State.Health.Status}}' <contenedor>   # healthy
```
