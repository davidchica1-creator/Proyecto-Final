"""Funciones para abrir y cerrar la conexión con MongoDB."""
from typing import Any

from pymongo import ASCENDING, MongoClient
from pymongo.errors import PyMongoError

from persistencia.configuracion import CLAVES_PRIMARIAS, MONGODB_URI, NOMBRE_BASE_DATOS

cliente_mongodb: MongoClient | None = None
base_datos: Any = None


def conectar() -> Any:
    '''
    Autor:
    conectar
    Establece la conexión con MongoDB Atlas y crea índices únicos para las claves primarias.
    Devuelve la base de datos conectada o genera RuntimeError si falla la conexión.
    '''
    global cliente_mongodb, base_datos
    if base_datos is not None:
        return base_datos
    if not MONGODB_URI:
        raise RuntimeError("Defina MONGODB_URI en el archivo .env con su URI de Atlas.")
    try:
        cliente_mongodb = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=7000)
        cliente_mongodb.admin.command("ping")
        base_datos = cliente_mongodb[NOMBRE_BASE_DATOS]
        for nombre, campo in CLAVES_PRIMARIAS.items():
            base_datos[nombre].create_index([(campo, ASCENDING)], unique=True)
        return base_datos
    except PyMongoError as error:
        cerrar_conexion()
        raise RuntimeError(f"No fue posible conectar con MongoDB: {error}") from error


def cerrar_conexion() -> None:
    '''
    Autor:
    cerrar_conexion
    Cierra el cliente de MongoDB si existe y limpia las referencias de conexión activas.
    '''
    global cliente_mongodb, base_datos
    if cliente_mongodb is not None:
        cliente_mongodb.close()
    cliente_mongodb = None
    base_datos = None


def obtener_coleccion(nombre: str) -> Any:
    '''
    Autor:
    obtener_coleccion
    Comprueba que el nombre esté permitido y devuelve su colección de MongoDB.
    Genera ValueError si se solicita una colección desconocida.
    '''
    if nombre not in CLAVES_PRIMARIAS:
        raise ValueError(f"Colección desconocida: {nombre}")
    return conectar()[nombre]
