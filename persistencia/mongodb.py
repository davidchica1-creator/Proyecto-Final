"""Consultas y cambios CRUD que se ejecutan en MongoDB."""
import csv
from typing import Any

from pymongo import ASCENDING
from pymongo.errors import DuplicateKeyError, PyMongoError

from persistencia.configuracion import CLAVES_PRIMARIAS
from persistencia.conexion import obtener_coleccion
from persistencia.almacenamiento_local import inicializacion as almacenamiento_inicial
from persistencia.almacenamiento_local import operaciones as almacenamiento_local
from persistencia.almacenamiento_local.archivos import CARPETA_DATOS


def listar(nombre: str) -> list[dict]:
    '''
    Autor:
    listar
    Consulta todos los documentos de MongoDB ordenados por su clave primaria.
    Omite el campo interno _id y convierte los errores de base de datos en RuntimeError.
    '''
    campo = CLAVES_PRIMARIAS[nombre]
    try:
        return list(obtener_coleccion(nombre).find({}, {"_id": 0}).sort(campo, ASCENDING))
    except PyMongoError as error:
        raise RuntimeError(f"No fue posible listar {nombre} en MongoDB: {error}") from error


def buscar(nombre: str, identificador: int) -> dict | None:
    '''
    Autor:
    buscar
    Busca en MongoDB un documento por su clave primaria.
    Devuelve el documento sin _id o None si no existe.
    '''
    campo = CLAVES_PRIMARIAS[nombre]
    try:
        return obtener_coleccion(nombre).find_one({campo: identificador}, {"_id": 0})
    except PyMongoError as error:
        raise RuntimeError(f"No fue posible buscar en {nombre} en MongoDB: {error}") from error


def insertar(nombre: str, documento: dict) -> tuple[bool, str]:
    '''
    Autor:
    insertar
    Inserta el documento en MongoDB y luego intenta actualizar la copia local.
    Devuelve el resultado y un mensaje, incluidos errores de duplicación o de conexión.
    '''
    try:
        documento_local = {
            campo: valor for campo, valor in documento.items() if campo != "_id"
        }
        obtener_coleccion(nombre).insert_one(documento.copy())
        aviso = reflejar_cambio_local(
            lambda: almacenamiento_local.insertar(nombre, documento_local)
        )
        mensaje = "Registro guardado correctamente."
        return True, f"{mensaje} {aviso}" if aviso else mensaje
    except DuplicateKeyError:
        return False, f"Ya existe un valor para {CLAVES_PRIMARIAS[nombre]}."
    except PyMongoError as error:
        return False, f"No se pudo guardar: {error}"


def actualizar(nombre: str, identificador: int, cambios: dict) -> tuple[bool, str]:
    '''
    Autor:
    actualizar
    Actualiza en MongoDB el documento identificado y luego refleja el cambio localmente.
    Devuelve el resultado y un mensaje, o genera RuntimeError si MongoDB falla.
    '''
    try:
        resultado = obtener_coleccion(nombre).update_one(
            {CLAVES_PRIMARIAS[nombre]: identificador}, {"$set": cambios}
        )
        if resultado.matched_count:
            aviso = reflejar_cambio_local(
                lambda: almacenamiento_local.actualizar(nombre, identificador, cambios)
            )
            mensaje = "Registro actualizado correctamente."
            return True, f"{mensaje} {aviso}" if aviso else mensaje
        return False, "No se encontró el registro."
    except PyMongoError as error:
        raise RuntimeError(f"No fue posible actualizar en {nombre} en MongoDB: {error}") from error


def eliminar(nombre: str, identificador: int) -> tuple[bool, str]:
    '''
    Autor:
    eliminar
    Elimina en MongoDB el documento identificado y luego refleja el cambio localmente.
    Devuelve el resultado y un mensaje, o genera RuntimeError si MongoDB falla.
    '''
    try:
        resultado = obtener_coleccion(nombre).delete_one(
            {CLAVES_PRIMARIAS[nombre]: identificador}
        )
        if resultado.deleted_count:
            aviso = reflejar_cambio_local(
                lambda: almacenamiento_local.eliminar(nombre, identificador)
            )
            mensaje = "Registro eliminado correctamente."
            return True, f"{mensaje} {aviso}" if aviso else mensaje
        return False, "No se encontró el registro."
    except PyMongoError as error:
        raise RuntimeError(f"No fue posible eliminar en {nombre} en MongoDB: {error}") from error


def listar_opciones(nombre: str, campos: list[str]) -> list[dict]:
    '''
    Autor:
    listar_opciones
    Consulta solo los campos solicitados y ordena los resultados por el primer campo.
    Devuelve los registros que se mostrarán como opciones en los formularios.
    '''
    proyeccion = {"_id": 0, **{campo: 1 for campo in campos}}
    try:
        return list(
            obtener_coleccion(nombre).find({}, proyeccion).sort(campos[0], ASCENDING)
        )
    except PyMongoError as error:
        raise RuntimeError(f"No fue posible listar {nombre} en MongoDB: {error}") from error


def reflejar_cambio_local(guardar: Any) -> str | None:
    '''
    Autor:
    reflejar_cambio_local
    Actualiza la copia local después de un cambio confirmado en MongoDB.
    Devuelve None si se guardó o un aviso si falla el respaldo local.
    '''
    try:
        if not CARPETA_DATOS.exists():
            almacenamiento_inicial.inicializar()
        resultado = guardar()
        if isinstance(resultado, tuple) and resultado and resultado[0] is False:
            return f"Aviso: MongoDB guardó el cambio, pero la copia local no se actualizó: {resultado[1]}"
        return None
    except (OSError, ValueError, KeyError, TypeError, AttributeError, csv.Error) as error:
        return f"Aviso: MongoDB guardó el cambio, pero la copia local no se actualizó ({error})."
