from __future__ import annotations  # Se importa future annotatios para que se permita referencias referencais de tipos que no se han definido aun

from sqlalchemy import String, text, Boolean, Integer, Column, DateTime, func, ForeignKey  # Se importan tipos de datos y funciones de SQLAlchemy para definir modelos y ejecutar consultas
from sqlalchemy.orm import relationship, Mapped, mapped_column  # Se importan relationship, Mapped y mapped_column para definir relaciones entre modelos y mapear atributos de clase a columnas de base de datos
from datetime import datetime
from app.database import Base  # Se importa la clase Base desde app.database para definir modelos de base de datos que heredan de ella

class Categoria(Base):

    __tablename__ = "categorias"  # Se define el nombre de la tabla en la base de datos

    id: Mapped[int] = mapped_column(
        primary_key=True,  # Se establece la columna 'id' como clave primaria
        index=True,  # Se crea un índice en la columna 'id' para mejorar el rendimiento de las consultas
    )
    nombre: Mapped[str] = mapped_column(
        String(50),  # Se define la columna 'nombre' como una cadena de texto con un máximo de 50 caracteres
        nullable=False,  # Se establece que la columna 'nombre' no puede ser nula
        unique=True,  # Se establece que los valores en la columna 'nombre' deben ser únicos
    )

    descripcion: Mapped[str | None] = mapped_column(
        String(255),  # Se define la columna 'descripcion' como una cadena de texto con un máximo de 255 caracteres
        nullable=True,  # Se establece que la columna 'descripcion' puede ser nula
    )

    activo: Mapped[bool] = mapped_column(
        Boolean,  # Se define la columna 'activo' como un tipo de dato booleano
        nullable=False,  # Se establece que la columna 'activo' no puede ser nula
        default=True,  # Se establece que el valor predeterminado de la columna 'activo' es True
    )

    fecha_creacion: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),  # Se define la columna 'fecha_creacion' como un tipo de dato DateTime con soporte para zona horaria
        server_default=func.now(),  # Se establece que el valor predeterminado de la columna 'fecha_creacion' es la fecha y hora actual
        nullable=False,  # Se establece que la columna 'fecha_creacion' no puede ser nula
    )

    fecha_actualizacion: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),  # Se define la columna 'fecha_actualizacion' como un DateTime(timezone=True) indicando que solo se reciben fechas y horas con informacion horaria
        server_default=func.now(),  # Se establece que el valor predeterminado de la columna 'fecha_actualizacion' es la fecha y hora actual
        onupdate=func.now(),  # Se establece que la columna 'fecha_actualizacion' se actualizará automáticamente con la fecha y hora actual cada vez que se modifique el registro
        nullable=False,  # Se establece que la columna 'fecha_actualizacion' no puede ser nula
    )

    productos: Mapped[list[Producto]] = relationship(
        "Producto",
        back_populates="categoria",  # Se establece la relación bidireccional con la clase Producto, indicando que la propiedad 'categoria' en Producto se corresponde con esta relación
    )