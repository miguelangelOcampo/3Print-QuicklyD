from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.producto import Producto
from app.models.categoria import Categoria
from app.schemas.producto import ProductoCreate, ProductoUpdate


#* clase para manejar error por una categoria no encontrada(No se usa HTTPException ya que no es una ruta, es un servicio)
class CategoriaNoEncontradaError(Exception):
    pass


#* Un producto necesita pertenecer a una categoria, por lo que antes de crearlo, editarlo o eliminarlo necesitamos saber a que categoria pertenece y si existe
def validar_categoria(db: Session, categoria_id: int): #Pedimos la sesion y el id de la categoria que queremos validar
    categoria = db.get(Categoria, categoria_id) #Buscamos de la tabla o clase categoria con el metodo get a partir de una llave primeria y su valor de registro (el id)
#$ el metodo get de Session nos permite buscar y obtener un registro utilizando una llave primaria a traves del id( o como se haya configurado la llave primaria)    
    
    if categoria is None: #Si no existe la categoria lanzamos la excepcion raise y detenemos la ejecucion del programa
        raise CategoriaNoEncontradaError(
            f"Categoria con id {categoria_id} no existe."
            )

def crear_producto(db: Session, datos: ProductoCreate):
    validar_categoria(db, datos.categoria_id) # Validamos que categoria existe antes de crear un producto
    nuevo_producto = Producto(**datos.model_dump()) # convertimos el objeto de la tabla producto a un diccionario y lo desempaquetamos con ** para usar sus atributos como argumentos
    db.add(nuevo_producto) 
    db.commit() # Guardamos los cambios en la base de datos
    db.refresh(nuevo_producto) # Actualizamos el objeto con los datos de la base de datos
    
    return nuevo_producto # Devolvemos el objeto completo ya guardado y con su id,

#* Obtener un solo producto por ID
def obtener_producto(db: Session, producto_id: int):

    consulta = select(Producto).where(
       Producto.id == producto_id 
    )
    return db.scalar(consulta) #$ Retorna el primer resultado de la consulta o None si no encuentra nada con scalar() y si queremos todos los resultados usamos scalars().all()

#* Obtener todos los productos con paginacion
def obtener_productos(db: Session, skip: int = 0, limit: int = 100):
    consulta = (
        select(Producto)
        .offset(skip) # Saltamos los primeros skip registros
        .limit(limit) # Limitamos el resultado a limit registros a 100
        .order_by(Producto.id) # Ordenamos por id ascendente
    )
    return db.scalars(consulta).all() # Devolvemos la consulta convirtiendo las tuplas en objetos (scalars) pasamos de [(<nombre: lampara>),(<nombre: Vaso>),]... a [<nombre: lampara>, <nombre: computadora>, ...] y luego lo metemos a una lista (.all) [Producto(nombre=lampara), Producto(nombre=computadora), ...]


#* Actualizar producto
def actualizar_producto(db: Session, producto: Producto, datos: ProductoUpdate):
    
    # Convertimos los datos que el cliente envia a un diccionario

    datos_actualizados = datos.model_dump(
        exclude_unset=True # obtenemos unicamente los campos enviados por el cliente, asi se evitan que se carguen campos que el cliente no envio
    )

    # Validacion de la existencia de una categoria antes de actualizar el producto

    if ("categoria_id" in datos_actualizados and datos_actualizados["categoria_id"] is not None): #$ Se comprueba que se envio una clave categoria_id y que no sea None
        validar_categoria(db, datos_actualizados["categoria_id"]) # consultamos si la categoría existe en la base de datos antes de actualizar. raise interrumple el flujo de la funcion actual lanzando una excepcion
    
    
    # Actualizamos los atributos del producto con los datos enviados por el cliente

    for clave, valor in datos_actualizados.items():
        setattr(producto, clave, valor) #$ la funcion setattr(object, name, value) object es el objeto al que se le asigna, name es el nombre del atributo que queremos modificar y value es el valor del atributo -> {"nombre":"iluminacion"}
        #* con el for recorremos los atributos y valores del objeto producto y le asignamos los valores que definimos antes atributo por atributo.

    db.commit()
    db.refresh(producto)
    return producto


#* Eliminar producto
def eliminar_producto(db: Session, producto: Producto):
    db.delete(producto)
    db.commit() 
    return True # Devolvemos True para indicar que se elimino correctamente el producto