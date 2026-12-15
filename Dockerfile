FROM python:3.12-slim

# Sin .pyc ni búfer en la salida: los registros aparecen en el momento.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PUERTO=8080

WORKDIR /app

# Usuario sin privilegios: el servicio no necesita ser root.
RUN useradd --system --no-create-home --shell /usr/sbin/nologin app

COPY hola.py textos.py api.py ./

USER app

EXPOSE 8080

# Usa Python (ya está en la imagen) en vez de curl, que la imagen slim no trae,
# y sin proxy, por si el entorno define HTTP_PROXY: la petición es local.
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD ["python", "-c", "import os, urllib.request as u; u.build_opener(u.ProxyHandler({})).open('http://127.0.0.1:' + os.environ.get('PUERTO', '8080') + '/salud', timeout=2)"]

CMD ["python", "api.py"]
