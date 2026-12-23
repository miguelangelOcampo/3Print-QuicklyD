from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db

from app.schemas.usuario import UsuarioCreate, UsuarioUpdate, UsuarioResponse

from app.services import usuario_service

router = APIRouter(
    prefix="/usuarios",
    tags=["Usuarios"]
)

#* CREAR USUARIO metodo POST
@router.post("/", response_model=UsuarioResponse, status_code=status.HTTP_201_CREATED)
def crear_usuario(datos: UsuarioCreate, db: Session = Depends(get_db)):
    try:
        return usuario_service.crear_usuario(db, datos)
    #! Capturamos la excepcion de un usuario existente
    except usuario_service.UsuarioExistenteError as error:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(error))
    
    #! Capturamos la excepción de un error de integridad como un correo duplicado
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="El correo electronico ya está registrado.")

#* OBTENER TODOS LOS USUARIOS metodo GET
@router.get("/", response_model=list[UsuarioResponse])
def obtener_usuarios(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return usuario_service.obtener_usuarios(db, skip, limit)

#* OBTENER USUARIO POR ID metodo GET
@router.get("/{usuario_id}", response_model=UsuarioResponse)
def obtener_usuario(usuario_id: int, db: Session = Depends(get_db)):
    usuario = usuario_service.obtener_usuario(db, usuario_id)

    if usuario is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El usuario no existe."
        )

    return usuario


#* ACTUALIZAR USUARIO metodo PATCH
@router.patch("/{usuario_id}", response_model=UsuarioResponse)
def actualizar_usuario(usuario_id: int,datos: UsuarioUpdate,db: Session = Depends(get_db)):
    usuario = usuario_service.obtener_usuario(db, usuario_id)

    if usuario is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El usuario no existe."
        )

    try:
        return usuario_service.actualizar_usuario(db, usuario, datos)

    #! Capturamos la excepcion de un correo que ya pertenece a otro usuario
    except usuario_service.UsuarioExistenteError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )

    #! Capturamos errores de integridad de la base de datos
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="No se pudo actualizar el usuario por un conflicto de integridad."
        )


#* ELIMINAR USUARIO metodo DELETE
@router.delete("/{usuario_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_usuario(usuario_id: int, db: Session = Depends(get_db)):
    usuario = usuario_service.obtener_usuario(db, usuario_id)

    if usuario is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El usuario no existe."
        )

    usuario_service.eliminar_usuario(db, usuario)