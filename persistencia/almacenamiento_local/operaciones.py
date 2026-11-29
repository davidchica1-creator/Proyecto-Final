"""Operaciones CRUD que trabajan sobre los archivos locales."""
from persistencia.almacenamiento_local.archivos import CLAVES, leer_archivo, guardar_archivo


def listar(nombre: str) -> list[dict]:
    '''
    Autor:
    listar
    Lee los registros locales de una colección y los ordena por su clave primaria.
    Devuelve la lista ordenada.
    '''
    campo = CLAVES[nombre]
    return sorted(leer_archivo(nombre), key=lambda registro: registro[campo])


def buscar(nombre: str, identificador: int) -> dict | None:
    '''
    Autor:
    buscar
    Busca en los archivos locales el registro cuya clave coincide con el identificador.
    Devuelve el documento encontrado o None si no existe.
    '''
    campo = CLAVES[nombre]
    return next((registro for registro in leer_archivo(nombre) if registro.get(campo) == identificador), None)


def listar_opciones(nombre: str, campos: list[str]) -> list[dict]:
    '''
    Autor:
    listar_opciones
    Devuelve los registros locales reducidos a los campos solicitados para mostrarlos
    como opciones en los formularios.
    '''
    return [
        {campo: registro[campo] for campo in campos if campo in registro}
        for registro in listar(nombre)
    ]


def insertar(nombre: str, documento: dict) -> tuple[bool, str]:
    '''
    Autor:
    insertar
    Comprueba que la clave primaria no esté repetida, agrega el documento y guarda
    la colección completa en su archivo local. Devuelve el resultado y un mensaje.
    '''
    registros = leer_archivo(nombre)
    campo = CLAVES[nombre]
    if any(registro.get(campo) == documento[campo] for registro in registros):
        return False, f"Ya existe un valor para {campo}."
    registros.append(documento)
    guardar_archivo(nombre, registros)
    return True, "Registro guardado en el equipo."


def actualizar(nombre: str, identificador: int, cambios: dict) -> tuple[bool, str]:
    '''
    Autor:
    actualizar
    Busca el documento por su clave, aplica los cambios y guarda la colección local.
    Devuelve el resultado y un mensaje indicando si se encontró el registro.
    '''
    campo = CLAVES[nombre]
    registros = leer_archivo(nombre)
    for registro in registros:
        if registro.get(campo) == identificador:
            registro.update(cambios)
            guardar_archivo(nombre, registros)
            return True, "Registro actualizado en el equipo."
    return False, "No se encontró el registro."


def eliminar(nombre: str, identificador: int) -> tuple[bool, str]:
    '''
    Autor:
    eliminar
    Retira de la colección local el registro con la clave indicada y guarda el archivo.
    Devuelve el resultado y un mensaje indicando si se encontró el registro.
    '''
    campo = CLAVES[nombre]
    registros = leer_archivo(nombre)
    restantes = [registro for registro in registros if registro.get(campo) != identificador]
    if len(restantes) == len(registros):
        return False, "No se encontró el registro."
    guardar_archivo(nombre, restantes)
    return True, "Registro eliminado del equipo."
