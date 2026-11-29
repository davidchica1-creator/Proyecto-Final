"""Carga la semilla desde archivos externos del proyecto."""
import json
from pathlib import Path

import crud_db
from carga_archivos import importar_equipos

RUTA_PROYECTO = Path(__file__).resolve().parent
RUTA_SEMILLA = RUTA_PROYECTO / "datos_iniciales"


def leer_catalogo(nombre_archivo: str) -> list[dict]:
    '''
    Autor:
    leer_catalogo
    Abre un archivo JSON de la carpeta de datos iniciales y valida que contenga
    una lista de objetos. Devuelve los documentos del catálogo.
    '''
    ruta = RUTA_SEMILLA / nombre_archivo
    with ruta.open(encoding="utf-8-sig") as archivo:
        datos = json.load(archivo)
    if not isinstance(datos, list) or not all(isinstance(item, dict) for item in datos):
        raise ValueError(f"{ruta.name} debe contener una lista de objetos JSON.")
    return datos


def insertar_catalogo(coleccion: str, documentos: list[dict]) -> None:
    '''
    Autor:
    insertar_catalogo
    Revisa los documentos del catálogo y agrega a la colección solo los que todavía
    no existen, conservando los registros que ya están guardados.
    '''
    campo_clave = crud_db.CLAVES_PRIMARIAS[coleccion]
    for documento in documentos:
        identificador = documento[campo_clave]
        if crud_db.buscar(coleccion, identificador) is None:
            insertado, mensaje = crud_db.insertar(coleccion, documento)
            print(mensaje)
        else:
            print(f"{coleccion}: {identificador} ya existe; se conserva.")


def cargar_datos_iniciales() -> None:
    '''
    Autor:
    cargar_datos_iniciales
    Conecta con MongoDB, carga responsables y ubicaciones de los catálogos JSON,
    importa equipos desde sus archivos y cierra la conexión al finalizar.
    '''
    crud_db.conectar()
    try:
        insertar_catalogo("responsables", leer_catalogo("responsables.json"))
        insertar_catalogo("ubicaciones", leer_catalogo("ubicaciones.json"))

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
