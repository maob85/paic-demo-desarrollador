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

## API mínima en Python

`api.py` es un servicio HTTP hecho solo con la biblioteca estándar. Reutiliza `saludar` de `hola.py`; los textos están en `textos.py`.

| Petición | Respuesta |
| --- | --- |
| `GET /salud` | 200 `{"estado": "ok"}` |
| `GET /hola?nombre=Ana&idioma=en` | 200 `{"mensaje": "Hello, Ana"}` (`idioma` es opcional; por defecto, `es`) |
| `GET /hola` sin `nombre`, con el nombre vacío o con un idioma desconocido | 400 `{"error": "…"}` con el motivo |
| Cualquier otra ruta | 404 `{"error": "…"}` |

- Ejecutarlo: `python api.py`. Escucha en el puerto de la variable `PUERTO` (8080 por defecto), por ejemplo `PUERTO=9000 python api.py`.
- Probarlo a mano: `curl "http://localhost:8080/hola?nombre=Ana&idioma=en"`.
- Pruebas: `python -m unittest` (ejecuta también las del saludo). Las de la API levantan el servidor en un puerto libre que elige el sistema.

### Contenedor

El `Dockerfile` parte de `python:3.12-slim`, copia solo `hola.py`, `textos.py` y `api.py`, y ejecuta `python api.py` con un usuario sin privilegios (`app`). Expone el puerto 8080 y tiene un `HEALTHCHECK` que cada 30 s pide `/salud`; si falla tres veces seguidas, Docker marca el contenedor como `unhealthy`.

```sh
docker build -t paic-demo-api .
docker run --rm -p 8080:8080 paic-demo-api
docker inspect --format '{{.State.Health.Status}}' <contenedor>   # healthy tras unos segundos
```
