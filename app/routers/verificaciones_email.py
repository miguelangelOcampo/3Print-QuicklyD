from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.verificacion_email import VerificacionEmailRequest
from app.services import usuario_service, verificacion_email_service


router = APIRouter(
    prefix="/verificaciones-email",
    tags=["Verificaciones de correo"]
)


#* VERIFICAR CORREO ELECTRONICO metodo POST
@router.post("/verificar", status_code=status.HTTP_200_OK)
def verificar_email(datos: VerificacionEmailRequest, db: Session = Depends(get_db)):

    # Buscamos al usuario mediante su correo electrónico.
    usuario = usuario_service.obtener_usuario_por_email(db, datos.email)

    if usuario is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No se encontró un usuario con ese correo electrónico."
        )

    # Comprobamos si el correo ya fue verificado.
    if usuario.email_verificado:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El correo electrónico ya se encuentra verificado."
        )

    try:
        usuario = verificacion_email_service.verificar_codigo_email(
            db,
            usuario,
            datos.codigo
        )

        return {
            "mensaje": "Correo electrónico verificado correctamente.",
            "email_verificado": usuario.email_verificado
        }

    except verificacion_email_service.CodigoVerificacionExpiradoError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )

    except verificacion_email_service.CodigoVerificacionInvalidoError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )