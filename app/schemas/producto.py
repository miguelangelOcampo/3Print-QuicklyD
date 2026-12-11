from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

#* Esquema base para productos (Define los campos comunes entre los modelos)

class ProductoBase(BaseModel): # Heredamos de BaseModel para poder usar las funcionalidades de Pydantic
    nombre: str = Field(
        min_length=1,
        max_length=150,
    )

    descripcion: str | None = None

    stock: int = Field(
        ge=0,
        default=0
    )

    precio: Decimal = Field(
        gt=0,
        max_digits=10, #Numero maximo de digitos que tendra el precio
        decimal_places=2 # Numero maximo de decimales 
    )

    activo: bool = Field(
        default=True
    )

    categoria_id: int = Field(
        gt=0
    )

#* Esquema para crear productos 
class ProductoCreate(ProductoBase): # Heredamos de ProductoBase ya que necesitamos los mismos campos para crear un producto
    activo: bool = True             # Modificamos solo el atributo activo como True por defecto

#* Esquema para actualizar productos 
class ProductoUpdate(BaseModel):
    nombre: str | None = Field(
        default=None,
        min_length=1,
        max_length=150
    )

    descripcion: str | None = None

    stock: int | None = Field(
        default=None,
        ge=0
    )

    precio: Decimal | None = Field(
        default=None,
        gt=0,
        max_digits=10,
        decimal_places=2
    )

    activo: bool | None = None

    categoria_id: int | None = Field(
        default=None,
        gt=0
    )

#* Esquema para responder al cliente (Mostrar un producto al cliente)
class ProductoResponse(ProductoBase):

    model_config = ConfigDict(from_attributes=True)
    id: int
    activo: bool
    fecha_creacion: datetime
    fecha_actualizacion: datetime

#* Nota: tenemos un esquema para eliminar productos ya que no necesitamos enviarle nada al cliente,
#* solo necesitamos el id del producto que queremos eliminar y eso lo hacemos en la ruta.