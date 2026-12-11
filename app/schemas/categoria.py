from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field # Librerias para validacion de datos 
#$ Field permite establecer reglas
#$ BaseModel nos da 

#* Esquema Base(Define los campos comunes entre los modelos)
#* =============================

class CategoriaBase(BaseModel):
    nombre: str = Field( # Campo de nombre de la categoria
        min_length=1,  # Minimo de caracteres
        max_length=50, # Maximo de caracteres
    )
    descripcion : str | None = Field( # Descripcion puede ser str o estar vacia
        default=None, 
        max_length=255,
    )

#* Esquema para crear categorias(Valida los datos para registrar)
#* =============================
class CategoriaCreate(CategoriaBase):
    activo: bool = True

#* Esquema para actualizar las categorias(permite modificar campos)
#* =============================
class CategoriaUpdate(CategoriaBase):
    nombre: str | None = Field(
        default = None,
        min_length=1, 
        max_length=50,
    )
    descripcion : str | None = Field(
        default= None,
        max_length=255,
    )
    activo: bool | None = None

#* Esquema para responder al cliente(Mostrar una categoria al cliente)
#* =============================

class CategoriaResponse(CategoriaBase):
    model_config = ConfigDict(from_attributes=True) #* Permite que se puedan leer los atributos directamente del objeto, ya no tendriamos que extrear cada atributo de forma manual
    id: int                                         #* Entonces no tendriamos que hacer categoria.id, categoria.nombre, etc..
    activo: bool
    fecha_creacion: datetime
    fecha_actualizacion: datetime
    
#* Nota: tenemos un esquema para eliminar categorias ya que no necesitamos enviarle nada al cliente,
#* solo necesitamos el id de la categoria que queremos eliminar y eso lo hacemos en la ruta.