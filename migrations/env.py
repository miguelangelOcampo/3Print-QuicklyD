from logging.config import fileConfig # Permite configurar y ejecutar las migraciones

from alembic import context #Permite configurar y ejecutar las migraciones

from app.database import Base, engine #Metadatos de modelos SQLalchemy y reutiliza la conexion
from app.models import Categoria, Producto
from app.core.config import settings #Permite acceder a las variables de configuracion del .env


# ==========================================
# CONFIGURACION DE ALEMBIC
# ==========================================

config = context.config

# Configuracion del sistema de registros (logging)
if config.config_file_name is not None:
    fileConfig(config.config_file_name)


# Metadatos de los modelos SQLAlchemy
target_metadata = Base.metadata


#todo MIGRACIONES EN MODO OFFLINE
# nos deja generar instrucciones sin generar conexion activas con PostgreSQL que luego se podrian migrar
def run_migrations_offline() -> None:

    # Se obtiene la URL de conexion desde las variables de entorno
    database_url = settings.DATABASE_URL.get_secret_value()

    context.configure(
        url=database_url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True, #Permite que Alembic compare los tipos de datos de las columnas
    )

    with context.begin_transaction():
        context.run_migrations()

#todo MIGRACIONES EN MODO ONLINE
# Ejecutar migraciones con conexion activa a PostgreSQL aprovechando el motor que ya configuramos en app/database.py
def run_migrations_online() -> None:

    # Se reutiliza el engine configurado en app/database.py
    with engine.connect() as connection:

        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()


# ==========================================
# EJECUCION DE MIGRACIONES
# ==========================================

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()