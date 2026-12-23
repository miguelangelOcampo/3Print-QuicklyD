from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, EmailStr


class VerificacionEmailCreate(BaseModel):
    usuario_id: int = Field(gt=0)

#* Respuesta datos que devuelve al cliente
class VerificacionEmailResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    usuario_id: int
    fecha_expiracion: datetime
    fecha_creacion: datetime
    activo: bool
    
#* Solicitud datos que envia el cliente a la API 
class VerificacionEmailRequest(BaseModel):
    email: EmailStr
    codigo: str = Field(pattern=r"^\d{6}$") #Indica que se debe cumplir una expresion regular (Regla parametrizada) se usa string por que puede comenzar por 0 
    #$ ^>Indica el inicio del texto, \d: Indica que debe contener un digito del 0-9, {6}: Exige seis digitos exactamente, $: Indica el final del texto