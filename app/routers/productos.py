from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db # obtenemos la sesion de la base de datos para poder hacer consultas y transacciones
from app.schemas.producto import (ProductoCreate,ProductoUpdate,ProductoResponse) # importamos funciones de los esquemas de producto

from app.services import producto_service


router = APIRouter(prefix="/productos", tags=["Productos"]) #* Prefijo y agrupacion del router productos


#* CREAR PRODUCTO metodo POST

@router.post("/",response_model=ProductoResponse, status_code=status.HTTP_201_CREATED) # le inidicamos la ruta donde escucha el endpoint, el modelo de respuesta que debe cumplir (modelo general de respuesta de schemas) y el codigo de estado que debe devolver
def crear_producto(datos: ProductoCreate, db: Session = Depends(get_db)): # pasamos como argumentos los datos que el cliente envia (del schema) y con Depends(get_db) Nos evitamos el abrir y cerrar la sesion en cada una de las rutas
    try:
        return producto_service.crear_producto(db, datos)

    except producto_service.CategoriaNoEncontradaError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=str(error))

    except IntegrityError:
        db.rollback() #$ el metodo rollback() de la sesión de SQLAlchemy revierte cualquier cambio que se haya hecho a la BD durante la transacción actual, devolviendo la BD a su estado anterior
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="Ya existe un producto con ese nombre o se incumplió una restricción.")


#* OBTENER TODOS LOS PRODUCTOS
@router.get("/",response_model=list[ProductoResponse]) # le indicamos que cuando devuelva el modelo de respuesta este sera en una lista ( lo ideal por que imprimiremos varios datos)
def obtener_productos(skip: int = Query(default=0, ge=0),limit: int = Query(default=100, ge=1, le=100),db: Session = Depends(get_db)):
    return producto_service.obtener_productos(db,skip,limit)


#* OBTENER PRODUCTO POR ID
@router.get("/{producto_id}",response_model=ProductoResponse)
def obtener_producto(producto_id: int,db: Session = Depends(get_db)):

    producto = producto_service.obtener_producto(db,producto_id)

    if producto is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Producto no encontrado.")
    return producto


#* ACTUALIZAR PRODUCTO
@router.patch("/{producto_id}",response_model=ProductoResponse)
def actualizar_producto(producto_id: int,datos: ProductoUpdate,db: Session = Depends(get_db)):

    producto = producto_service.obtener_producto(db,producto_id)

    if producto is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Producto no encontrado."
        )
    try:
        return producto_service.actualizar_producto(
            db,
            producto,
            datos
        )

    except producto_service.CategoriaNoEncontradaError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=str(error))

    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="No se pudo actualizar el producto por una restricción de la base de datos.")


#* ELIMINAR PRODUCTO

@router.delete("/{producto_id}")
def eliminar_producto(producto_id: int,db: Session = Depends(get_db)):

    producto = producto_service.obtener_producto(db,producto_id)
    
    if producto is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Producto no encontrado.")
    try:
        producto_service.eliminar_producto(db, producto)
        return {
            "mensaje": "Producto eliminado correctamente."
        }
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="No se puede eliminar el producto porque tiene registros asociados.")