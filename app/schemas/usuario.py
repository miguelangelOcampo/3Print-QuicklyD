from decimal import Decimal
from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict, EmailStr

class UsuarioBase(BaseModel):
    nombre: str = Field(min_length=1,max_length=100)
    email: EmailStr

# Recibe datos del usuario para crearse
class UsuarioCreate(UsuarioBase):
    password: str = Field(min_length=8,max_length=128)
    telefono: str | None = Field(default=None, max_length=20)
#$ No agregamos ni el rol o el atributo activo, para evitar que un usuario pueda modificar sus permisos
    


# Recibe datos del usuario para actualizarse
class UsuarioUpdate(BaseModel):
    nombre: str  = Field(default=None, min_length=1, max_length=100)
    email: EmailStr | None = None
    password: str | None = Field(default=None, min_length=8, max_length=128)
    telefono: str | None = Field(default=None, min_length=1, max_length=20)
    activo: bool | None = None

#$ Respuestas (Nunca devolvemos la contraseña al cliente, por eso no la incluimos en el esquema de respuesta)
class UsuarioResponse(UsuarioBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    telefono: str | None
    email_verificado: bool
    activo: bool
    fecha_registro: datetime
    fecha_actualizacion: datetime
    rol: str