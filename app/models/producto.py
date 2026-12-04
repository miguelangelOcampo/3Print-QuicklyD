from __future__ import annotations
from sqlalchemy import String, Text, Boolean, Integer, Numeric, Column, DateTime, func, ForeignKey, CheckConstraint  # Se importan tipos de datos y funciones de SQLAlchemy para definir modelos y ejecutar consultas
from sqlalchemy.orm import relationship, Mapped, mapped_column  # Se importan relationship, Mapped y mapped_column para definir relaciones entre modelos y mapear atributos de clase a columnas de base de datos
from datetime import datetime
from decimal import Decimal
from app.database import Base  # Se importa la clase Base desde app.database para definir modelos de base de datos que heredan de ella

class Producto(Base):
    __tablename__ = "productos"

    # Se definen restricciones de verificación para las columnas 'precio' y 'stock' para asegurar que sus valores sean mayores o iguales a cero
    __table_args__ = (
        CheckConstraint(
            "precio >= 0",
            name="check_producto_precio"
        ),
        CheckConstraint(
            "stock >= 0",
            name="check_producto_stock"
        )
    )

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True,
    )
    nombre: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
        unique=True,
    )
    descripcion: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )
    precio: Mapped[Decimal] = mapped_column(
        Numeric(10, 2),  # cantida maxima de 10 digitos y 2 de digitos decimales
        nullable=False,
    )
    stock: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )
    activo: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )

   #Relaciones

    categoria_id: Mapped[int] = mapped_column(
        ForeignKey("categorias.id", ondelete="RESTRICT"),  # Se establece una clave foránea que referencia la columna 'id' de la tabla 'categorias', con eliminación en restricción (no se permite eliminar una categoría si hay productos asociados)
        nullable=False,
    )
    categoria: Mapped[Categoria] = relationship(
        "Categoria",
        back_populates="productos",  # Permite acceder a productos o categorias asociados de uno con respecto al otro entre modelos ORM
    )
    # Si exite un producto asociado a una categoria o viceversa se puede hacer producto.categoria

    fecha_creacion: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), # Se define la columna 'fecha_creacion' como un tipo de dato DateTime con soporte para zona horaria
        server_default=func.now(), # Se establece que el valor predeterminado de la columna 'fecha_creacion' es la fecha y hora actual
        nullable=False
    )

    fecha_actualizacion: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), # Se define la columna 'fecha_actualizacion' como un tipo de dato DateTime con soporte para zona horaria
        server_default=func.now(),
        onupdate=func.now(), # Se establece que el valor de la columna 'fecha_actualizacion' se actualice automáticamente cuando se modifique el registro
        nullable=False
    )