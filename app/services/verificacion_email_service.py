import secrets # Libreria usada para generar numeros aleatorios para seguridad y encriptacion
from datetime import datetime, timedelta, timezone

from argon2 import PasswordHasher 
from argon2.exceptions import VerifyMismatchError # Libreria usada para verificar el hash de contraseñas
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.usuario import Usuario
from app.models.verificacion_email import VerificacionEmail


password_hasher = PasswordHasher()


class CodigoVerificacionInvalidoError(Exception):
    pass


class CodigoVerificacionExpiradoError(Exception):
    pass


#$  Creamos un codigo de verificacion para el email

def crear_verificacion_email(db: Session, usuario: Usuario):
    
    #? 1° Generamos un código (Codigo que enviaremos al correo) aleatorio entre 0 a 900000 y le sumamos 100000 a ese numero para que tenga exactamente 6 digitos
    codigo = str(secrets.randbelow(900000) + 100000)
    # Generamos el hash del código para no almacenarlo en texto plano.
    codigo_hash = password_hasher.hash(codigo)

    #? 2° Buscamos codigos anteriormente activos
    verificaciones_anteriores = db.scalars(
        select(VerificacionEmail).where(
            VerificacionEmail.usuario_id == usuario.id,
            VerificacionEmail.activo == True
        )
    ).all()

    #? 3° Iteramos sobre los codigos guardados que estan activos y los desactivamos (Ahora son False)
    for verificacion in verificaciones_anteriores:
        verificacion.activo = False

    #? 4° Creamos el nuevo registro de verificación.
    nueva_verificacion = VerificacionEmail(
        usuario_id=usuario.id,
        codigo_hash=codigo_hash,
        fecha_expiracion=datetime.now(timezone.utc) + timedelta(minutes=5)
    )

    #? 5° Cargamos, hacemos la consulta y refrescamos la columna
    db.add(nueva_verificacion)
    db.commit()
    db.refresh(nueva_verificacion)

    # Retornamos el registro y el código original para poder enviarlo por correo.
    return nueva_verificacion, codigo

#$ Verificar el codigo enviado por el usuario
def verificar_codigo_email(db: Session, usuario: Usuario, codigo: str):
    #? 1° Buscamos el código de verificación activo más reciente del usuario ordenandolo por la fecha de creacion.
    consulta = (
        select(VerificacionEmail)
        .where(
            VerificacionEmail.usuario_id == usuario.id,
            VerificacionEmail.activo == True
        )
        .order_by(VerificacionEmail.fecha_creacion.desc())
    )

    # Devolvemos solo el primer valor de la tabla
    verificacion = db.scalar(consulta)

    #! Si este primer valor se encuentra vacio, lanzamos el error
    if verificacion is None:
        raise CodigoVerificacionInvalidoError(
            "No existe un código de verificación pendiente."
        )

    #! Comprobamos si el código ya expiró.
    # si la fecha de expiracion es menor a el tiempo hora y minutos actuales del sistema operativo donde se ejecuta
    if verificacion.fecha_expiracion <= datetime.now(timezone.utc):
        verificacion.activo = False # Lo hacemos invalido si expira
        db.commit() # Guardamos los cambios en la base de datos

        raise CodigoVerificacionExpiradoError(
            "El código de verificación ha expirado."
        )

    #? 2° Comprobamos si el código introducido coincide con su hash.
    try:
        password_hasher.verify(verificacion.codigo_hash, codigo)
    except VerifyMismatchError:
        raise CodigoVerificacionInvalidoError(
            "El código de verificación es incorrecto."
        )

    #? 3° Marcamos el código inactivo una vez que se haya verificado correctamente
    verificacion.activo = False
    usuario.email_verificado = True

    db.commit()
    db.refresh(usuario)

    return usuario