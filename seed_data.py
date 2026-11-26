"""Carga la semilla desde archivos externos del proyecto."""
import json
from pathlib import Path

import crud_db
from carga_archivos import importar_equipos

RUTA_PROYECTO = Path(__file__).resolve().parent
RUTA_SEMILLA = RUTA_PROYECTO / "datos_iniciales"


def _leer_catalogo(nombre_archivo: str) -> list[dict]:
    """Lee un catálogo JSON. Args: nombre_archivo. Returns: documentos del catálogo."""
    ruta = RUTA_SEMILLA / nombre_archivo
    with ruta.open(encoding="utf-8-sig") as archivo:
        datos = json.load(archivo)
    if not isinstance(datos, list) or not all(isinstance(item, dict) for item in datos):
        raise ValueError(f"{ruta.name} debe contener una lista de objetos JSON.")
    return datos


def _insertar_catalogo(coleccion: str, documentos: list[dict]) -> None:
    """Inserta documentos faltantes sin reemplazar datos existentes."""
    campo_clave = crud_db.CLAVES_PRIMARIAS[coleccion]
    for documento in documentos:
        identificador = documento[campo_clave]
        if crud_db.buscar(coleccion, identificador) is None:
            _, mensaje = crud_db.insertar(coleccion, documento)
            print(mensaje)
        else:
            print(f"{coleccion}: {identificador} ya existe; se conserva.")


def cargar_datos_iniciales() -> None:
    """Carga responsables y ubicaciones desde JSON y equipos desde TXT, JSON y CSV."""
    crud_db.conectar()
    try:
        _insertar_catalogo("responsables", _leer_catalogo("responsables.json"))
        _insertar_catalogo("ubicaciones", _leer_catalogo("ubicaciones.json"))

        carpeta_equipos = RUTA_PROYECTO / "equipos"
        cantidad, avisos = importar_equipos(str(carpeta_equipos))
        print(f"Equipos importados desde archivos: {cantidad}")
        for aviso in avisos:
            print(f"- {aviso}")
    finally:
        crud_db.cerrar_conexion()


if __name__ == "__main__":
    try:
        cargar_datos_iniciales()
    except (RuntimeError, OSError, ValueError, KeyError, json.JSONDecodeError) as error:
        print(f"Error al cargar los datos iniciales: {error}")
