FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PUERTO=8080

WORKDIR /app

# Usuario sin privilegios: el servicio no necesita root.
RUN useradd --system --no-create-home --uid 10001 servicio

# Solo lo que necesita la API (biblioteca estándar, sin dependencias).
COPY --chown=root:root hola.py api.py textos.json ./

USER servicio

EXPOSE 8080

# Usa Python (la imagen slim no trae curl), el mismo PUERTO que el servicio y
# sin proxy, por si el entorno define HTTP_PROXY.
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD ["python", "-c", "import os, urllib.request as u; u.build_opener(u.ProxyHandler({})).open('http://127.0.0.1:%s/salud' % os.environ.get('PUERTO', '8080'), timeout=2)"]

CMD ["python", "api.py"]
