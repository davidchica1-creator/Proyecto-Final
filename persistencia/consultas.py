"""Consultas preparadas para mostrar equipos con sus relaciones."""
from persistencia.servicio import buscar, listar


def resolver_relaciones(equipo: dict) -> dict:
    '''
    Autor:
    resolver_relaciones
    Busca los datos asociados al responsable y a la ubicación de un equipo.
    Devuelve una copia del equipo con nombres legibles para mostrar en pantalla.
    '''
    responsable = buscar("responsables", equipo["codigo_responsable"])
    ubicacion = buscar("ubicaciones", equipo["codigo_ubicacion"])
    nombre_responsable = (
        f"{responsable['nombre']} {responsable['apellido']}"
        if responsable else "No encontrado"
    )
    nombre_ubicacion = ubicacion["nombre_ubicacion"] if ubicacion else "No encontrada"
    return {**equipo, "responsable": nombre_responsable, "ubicacion": nombre_ubicacion}


def buscar_equipo(numero_activo: int) -> dict | None:
    '''
    Autor:
    buscar_equipo
    Busca un equipo por su número de activo y añade los nombres de sus relaciones.
    Devuelve el equipo preparado para mostrar o None cuando no se encuentra.
    '''
    equipo = buscar("equipos", numero_activo)
    return resolver_relaciones(equipo) if equipo else None


def listar_equipos() -> list[dict]:
    '''
    Autor:
    listar_equipos
    Lista todos los equipos y reemplaza los códigos relacionados por nombres legibles.
    '''
    return [resolver_relaciones(equipo) for equipo in listar("equipos")]
