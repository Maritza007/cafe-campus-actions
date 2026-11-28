# Imagen base liviana con Python.
FROM python:3.12-slim

# Evita archivos .pyc y muestra logs en consola.
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Instala dependencias primero para aprovechar caché de Docker.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia el código de la aplicación.
COPY app ./app

# Puerto donde escucha FastAPI/Uvicorn.
EXPOSE 8000

# Comando de arranque del contenedor.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
