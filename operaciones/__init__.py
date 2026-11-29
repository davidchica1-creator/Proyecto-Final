"""Casos de uso para crear, consultar, actualizar, eliminar e importar registros."""
from operaciones.equipos import cargar_equipos_desde_archivos
from operaciones.registros import actualizar, buscar, crear, eliminar, listar_todos

__all__ = [
    "actualizar",
    "buscar",
    "cargar_equipos_desde_archivos",
    "crear",
    "eliminar",
    "listar_todos",
]
