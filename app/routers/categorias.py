from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.schemas.categoria import CategoriaCreate, CategoriaUpdate, CategoriaResponse
from app.services import categoria_service

router = APIRouter(prefix="/categorias", tags=["Categorias"]) #Prefico y agrupacion del router categorias

#Crear categoria
@router.post("/", response_model=CategoriaResponse, status_code=status.HTTP_201_CREATED) # Le indicamos que debe cumplir con un esquema previo (Utilizamos el esquema que creamos con pydantic para que los datos llegen correctos)
def crear_categoria(datos: CategoriaCreate, db: Session = Depends(get_db)):
    try:
        return categoria_service.crear_categoria(db,datos)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ya existe una categoria con ese nombre"
        )


# Consultar todas las categorias
@router.get("/", response_model=list[CategoriaResponse])
def consultar_categorias(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return categoria_service.obtener_categorias(db, skip, limit)


# Consultar categoria por ID
@router.get("/{categoria_id}",response_model=CategoriaResponse)
def consultar_categoria(categoria_id: int, db: Session = Depends(get_db)):
        categoria = categoria_service.obetener_categoria(db, categoria_id)
        
        if categoria is None:
             raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoria no encontrada")
        return categoria

# Actualizar una categoria
@router.patch("/{categoria_id}", response_model=CategoriaResponse)
def actualizar_categoria(categoria_id: int, datos: CategoriaUpdate, db: Session = Depends(get_db)):
    categoria = categoria_service.obetener_categoria(db, categoria_id)
    if categoria is None:
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoria no encontrada")
    
    try:
         return categoria_service.actualizar_categoria(db, categoria, datos)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="No se pudo actualizar la categoria. Verifica que el nombre no este duplicado")

# Eliminar una categoria
@router.delete("/{categoria_id}")
def eliminar_categoria(categoria_id: int, db: Session = Depends(get_db)):
    categoria = categoria_service.obetener_categoria(db, categoria_id)
    if categoria is None:
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Categoria no encontrada")
    try:
         categoria_service.eliminar_categoria(db, categoria)
         return{
              "mensaje":"Categoria eliminada correctamente."
         }
    except IntegrityError:
         db.rollback()
         raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="No se pudo eliminar la categoria. Verifica que la categoria no tenga productos asociados")

