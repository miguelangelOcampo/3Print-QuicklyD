from sqlalchemy import create_engine #$ Gestionar la conexion con PostgreSQL
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Session #$ Permite crear sesiones, definir modelos y manejar la base de datos

from app.core.config import settings #$ Importa la configuración de la aplicación que creamos

# Configuracion de la conexion con la base de datos

DATABASE_URL = settings.DATABASE_URL.get_secret_value() #$ Obtiene la URL de la base de datos desde config.py

# Administrador de conexiones con PostgreSQL
engine = create_engine(
    DATABASE_URL, #$ Crea un motor de base de datos con la URL obtenida
    pool_pre_ping=True  #$ Permite verificar la conexión antes de usarla
                       ) 

# Creacion de sesiones de base de datos (Nos permite configurar el control que tenemos sobre la base de datos)
SessionLocal = sessionmaker(
    autocommit=False, #$ Evita que los cambios se confirmen automaticamente en la base de datos
    autoflush=False, #$ Evita que los cambios se envien automaticamente a la base de datos
    bind=engine      #$ Vincula la sesión con el motor de base de datos creado anteriormente 
)


# CLase base para los modelos ORM (Permiten construiir bases de datos a partir de clases con Python)
class Base(DeclarativeBase):
    pass

# Dependencia para obtener una sesion, Proporciona una sesion de la BD cuando sea necesaria, para nuestro caso se utiliza en los endpoints de la API
def get_db():
    db: Session = SessionLocal() #$ Se guarda una sesion de la BD en la variable db
    try:
        yield db #$ "yield", funciona como un "return" pero pausa la ejecucion de la funcion en vez de finalizarla
    finally:
        db.close() #$ No importa el resultado, se cierra la base de datos al finalizar la operación