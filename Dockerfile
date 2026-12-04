# Construir la imagen de Docker para una aplicación FastAPI
FROM python:3.14-slim

# Establecer el directorio de trabajo
WORKDIR /app

# Instalar dependencias del sistema

#$ Copiamos los archivos de requerimientos y los instalamos
COPY requirements.txt .
#$ Comando para instalar las dependencias de Python
RUN pip install --no-cache-dir -r requirements.txt 

# Copia del código fuente de la aplicación al contenedor
#$ le decimos a Docker que copie el contenido de la carpeta app en el contenedor
COPY ./app ./app

# Iniciar FastAPI con Uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]