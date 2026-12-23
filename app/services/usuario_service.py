from sqlalchemy import select
from sqlalchemy.orm import Session
from argon2 import PasswordHasher # Importamos libreria para el hash de contraseñas

from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioCreate, UsuarioUpdate

password_hasher = PasswordHasher()

class UsuarioExistenteError(Exception):
    pass

# Buscar usuario por email
def obtener_usuario_por_email(db: Session, email: str):
    consulta = select(Usuario).where(Usuario.email == email)
    return db.scalar(consulta)

# Crear usuario
def crear_usuario(db: Session, datos: UsuarioCreate):

    #$ Comprobamos que el correo no esté registrado.
    usuario_existente = obtener_usuario_por_email(db, datos.email)

    if usuario_existente is not None:
        raise UsuarioExistenteError(
            "El correo electrónico ya está registrado."
        )

    # Generamos el hash de la contraseña.
    password_hash = password_hasher.hash(datos.password)

    # Excluimos la contraseña original de los datos.
    datos_usuario = datos.model_dump(exclude={"password"})

    # Creamos el objeto Usuario.
    nuevo_usuario = Usuario(
        **datos_usuario,
        password_hash=password_hash
    )

    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)

    return nuevo_usuario

# Obtener usuario por ID
def obtener_usuario(db: Session, usuario_id: int):

    consulta = select(Usuario).where(Usuario.id == usuario_id)
    return db.scalar(consulta)

# Obtener todos los usuarios
def obtener_usuarios(
    db: Session,
    skip: int= 0,
    limit: int=100):
    
    consulta = (
    select(Usuario)
    .offset(skip)
    .limit(limit)
    .order_by(Usuario.id)
    )
    return db.scalars(consulta).all()

def actualizar_usuario(
    db: Session,
    usuario: Usuario,
    datos: UsuarioUpdate):

    datos_actualizados = datos.model_dump(exclude_unset=True)

    # Comprobamos si se está intentando cambiar el correo.
    if "email" in datos_actualizados:

        usuario_existente = obtener_usuario_por_email(db, datos_actualizados["email"])

        # Verificamos si el correo ya está registrado por algún usuario.
        # Comprobamos que el usuario que tiene ese correo sea diferente al que estamos actualizando.
        if (usuario_existente is not None and usuario_existente.id != usuario.id):
            raise UsuarioExistenteError(
                "El correo electrónico ya está registrado."
            )

        # Si cambia el correo, debe volver a verificarse.
        if datos_actualizados["email"] != usuario.email:
            usuario.email_verificado = False

    # Si se actualiza la contraseña, generamos un nuevo hash.
    if "password" in datos_actualizados:

        password = datos_actualizados.pop("password")

        datos_actualizados["password_hash"] = password_hasher.hash(
            password
        )

    # Actualizamos los atributos del usuario.
    for clave, valor in datos_actualizados.items():
        setattr(usuario, clave, valor)

    db.commit()
    db.refresh(usuario)

    return usuario


# Eliminar usuario
def eliminar_usuario(db: Session, usuario: Usuario):

    db.delete(usuario)
    db.commit()

    return True