FROM python:3.11-slim-bookworm

WORKDIR /app
ENV PYTHONUNBUFFERED=1

# Paso 4: Instalar dependencias del sistema faltantes
RUN apt-get update && \
    apt-get install -y libgl1-mesa-glx libglib2.0-dev libfontconfig1 && \
    pip install --upgrade pip && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ .
COPY best_fresas.pt .
COPY .env .

RUN mkdir -p imgs

CMD ["python", "listener_serial.py"]