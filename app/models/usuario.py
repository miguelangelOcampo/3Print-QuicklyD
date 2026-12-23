from __future__ import annotations # libreria util para referencias de tipos que no se han definido aun

from datetime import datetime

from sqlalchemy import String, Boolean, DateTime, func, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    # Evita que alguien cree usuarios con roles que no existen
    __table_args__ = (
        CheckConstraint("rol IN ('cliente','administrador')", name="check_usuario_rol"),
    )

    id : Mapped[int] = mapped_column( #la clase Mapped nos permite mapear los atributos de la clase a las columnas de la base de datos, y mapped_column nos permite definir las propiedades de la columna, como el tipo de dato, si es clave primaria, si es unica, etc.
        primary_key=True,
        index=True,
        autoincrement=True
    )
    nombre : Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    email : Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        unique=True,
    )
    password_hash : Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )
    telefono : Mapped[str | None] = mapped_column(
        String(20),
        nullable=True
    )
    email_verificado : Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False
    )
    activo : Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True
    )
    fecha_registro : Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    fecha_actualizacion : Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now()
    )
    rol: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="cliente",
        server_default="cliente",
    )

    # Relaciones entre modelo usuario y verificacion de email, un usuario puede tener muchas verificaciones de email, pero una verificacion de email solo pertenece a un usuario
    verificaciones : Mapped[list[VerificacionEmail]] = relationship(
        "VerificacionEmail",
        back_populates="usuario", # permite acceder a las verificaciones de email de un usuario o al usuario de una verificacion de email
        cascade="all, delete-orphan", #Si se borra un usuario se borran todas sus verificaciones
        passive_deletes=True # Si se borra un usuario se borran todas sus verificaciones, pero si se borra una verificacion de email no se borra el usuario
    )

