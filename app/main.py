from fastapi import FastAPI, Depends, HTTPException # Se importa FastAPI para crear la aplicación, Depends para manejar dependencias y HTTPException para manejar errores HTTP
from sqlalchemy import text # Se importa text para ejecutar consultas SQL en la base de datos
from sqlalchemy.exc import SQLAlchemyError # Se importa SQLAlchemyError para manejar errores de SQLAlchemy
from sqlalchemy.orm import Session # Se importa Session para manejar sesiones de base de datos

from app.core.config import settings
from app.database import get_db

from app.routers import categorias #, productos

# Instancia principal
app = FastAPI(
    title=settings.APP_NAME,  # Se establece el nombre de la aplicación a partir de la configuración
    version=settings.APP_VERSION,  # Se establece la versión de la aplicación a partir de la
    debug=settings.DEBUG,  # Se establece el modo de depuración a partir de la configuración
)

# routers
app.include_router(categorias.router)
#$ app.include_router(productos.router)

# rutas para comprobacion de la aplicacion
@app.get("/")  # Se define una ruta GET en la raíz de la aplicación
def inicio():  
    return {"mensaje": "Bienvenido a la API de 3Print QuicklyD",
            "Aplicacion": settings.APP_NAME,
            "Version": settings.APP_VERSION,
    }

#Ruta de verificacion de la configuracion de la app
@app.get("/health")  # Se define una ruta GET en /health para verificar el estado de la aplicación
def health_check():
    return {"status": "ok", "message": "La aplicación está funcionando correctamente."}

# Verificacion de la base de datos 

@app.get("/health/database")
def health_check_database(db: Session = Depends(get_db)):  # Se define una ruta GET en /health/database para verificar la conexión a la base de datos
    try:
        db.execute(text("SELECT 1"))  # Se ejecuta una consulta SQL simple para verificar la conexión
        return {"status": "ok",
                "database": "conectado",
                "message": "La base de datos está funcionando correctamente."}
    
    except SQLAlchemyError as e:  # Se captura cualquier error de SQLAlchemy
        raise HTTPException(status_code=500,
                            detail=f"Error al conectar con la base de datos: {str(e)}")  # Se lanza una excepción HTTP con el error