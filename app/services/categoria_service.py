from sqlalchemy import select
from sqlalchemy.orm import Session # Libreria de SQLAlchemy para manejar metodos de consultas y mapeo de objetos a tablas de base de datos


from app.models.categoria import Categoria
from app.schemas.categoria import CategoriaUpdate, CategoriaCreate

#* Crear categoria  (Crea una categoria con los datos que se le pasan)

def crear_categoria(db: Session, datos: CategoriaCreate): #* Funcion que recibe como parametros: sesión (db) para poder hacer consultas y la informacion validada por pydantic (datos) para crear la categoria

    nueva_categoria = Categoria(
        **datos.model_dump() #Convertimos el objeto entregado por pydantic a un diccionario  y lo desempaquetamos con ** entregandonos los elementos como argumentos Categoria(nombre="Bases para lamparas", activa=True)
    )
    db.add(nueva_categoria)     # agrega el objeto a la sesion de SQLAlchemy
    db.commit()                 # Confirma y guarda los cambios en PostgreSQL
    db.refresh(nueva_categoria) # Actualiza el objeto con los datos de la base de datos
    return nueva_categoria #* Devuelve el objeto completo ya guardado y con su id, listo para enviarse como respuesta a la API.

#* Consultar categorias por ID (Consulta una categoria por ID)

def obetener_categoria(db: Session, categoria_id: int): # Recibimos la sesion de SQLAlchemy y el id de la categoria a consultar

    consulta = select(Categoria).where( # Hacemos una consulta tipo SELECT con un filtro WHERE 
        Categoria.id == categoria_id    # indicandole que queremos las categorias cuyo id sea igual al id que recibimos como argumento
     )
    return db.scalar(consulta)  #Retornamos el resultado de la consulta scalar devuelve solo el primer valor y None si no lo encuentra

#* Consultar todas las categorias (Consulta todas las categorias de la BD)

def obtener_categorias(db: Session, skip: int = 0, limit: int = 100): # Recibimos la sesion de SQLAlchemy y los parametros de paginacion skip y limit
    consulta = (
        select(Categoria) # Seleccionamos todas las categorias
        .offset(skip) # Se salta los primeros skip registros
        .limit(limit) # Limitamos el resultado a limit registros
        .order_by(Categoria.id) #Ordenamos el id en ascendente
    )
    return db.scalars(consulta).all() #Devolvemos la consulta convirtiendo las tuplas en objetos (scalars) y luego lo metemos a una lista (.all)

#* Actualizar categoria (Funcion para actualizar uno o varios campos de categoria)

def actualizar_categoria(db: Session, categoria: Categoria, datos: CategoriaUpdate): #Como parametros necesitamos la sesion, el objeto categoria(SON LOS DATOS QUE MODIFICAREMOS) y los datos de categoria (LOS NUEVOS DATOS QUE CAMBIAMOS)

    datos_actualizados = datos.model_dump( #Convertimos los datos que el cliente envia a un diccionario
        exclude_unset=True # obtiene unicamente los campos enviados por el cliente, asi se evitan que se cargen campos nulos que el usuario no puso
    )

    for clave, valor in datos_actualizados.items(): # el metodo .items nos permite desempaquetar clave y valor de los diccionario, asi podemos recorrer ambos en un solo for
        setattr(categoria, clave, valor) #$ la funcion setattr(object, name, value) object es el objeto al que se le asigna, name es el nombre del atributo que queremos modificar y value es el valor del atributo -> {"nombre":"iluminacion"}
        #* con el for recorremos los atributos y valores del objeto categoria y le asignamos los valores que definimos antes atributo por atributo.
    db.commit()
    db.refresh(categoria)
    return categoria


#* Eliminar categoria (Elimina una categoria que conozcamos por su id)

def eliminar_categoria(db: Session, categoria: Categoria):
    db.delete(categoria)
    db.commit()
    return True # el tru solo se usa para validar que la operacion se realizo correctamente (si llego hasta este punto del codigo)