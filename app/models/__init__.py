# Este archivo permite importar todas las clases de los modelos en un solo lugar
from app.models.categoria import Categoria
from app.models.producto import Producto
from app.models.usuario import Usuario
from app.models.verificacion_email import VerificacionEmail

__all__ = [
    "Categoria",
    "Producto",
    "Usuario",
    "VerificacionEmail"
]