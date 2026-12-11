# Este archivo permite importar todas las clases de los modelos en un solo lugar
from app.models.categoria import Categoria
from app.models.producto import Producto

__all__ = [
    "Categoria",
    "Producto"
]