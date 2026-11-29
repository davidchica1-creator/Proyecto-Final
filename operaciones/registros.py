"""Casos de uso CRUD para equipos, responsables y ubicaciones."""
import crud_db
from formularios import capturar_cambios, crear_documento
from presentacion import COLUMNAS, mostrar_tabla
from validaciones.entradas import leer_entero

CLAVES_PRIMARIAS = {
    "equipos": "numero_activo",
    "responsables": "codigo_responsable",
    "ubicaciones": "codigo_ubicacion",
}


def crear(coleccion: str) -> None:
    '''
    Autor:
    crear
    Solicita mediante el formulario los datos de un nuevo registro para la colección
    y envía el documento a la capa de persistencia para guardarlo.
    '''
    guardado, mensaje = crud_db.insertar(coleccion, crear_documento(coleccion))
    print(mensaje)


def actualizar(coleccion: str) -> None:
    '''
    Autor:
    actualizar
    Pide la clave del registro, lo busca, solicita los campos que se desean cambiar
    y guarda los cambios cuando el registro existe y hay modificaciones.
    '''
    campo_clave = CLAVES_PRIMARIAS[coleccion]
    identificador = leer_entero(f"Ingrese {campo_clave}: ")
    actual = crud_db.buscar(coleccion, identificador)
    if actual is None:
        print("No se encontró el registro.")
        return
    cambios = capturar_cambios(coleccion, actual)
    if not cambios:
        print("No se realizaron cambios.")
        return
    actualizado, mensaje = crud_db.actualizar(coleccion, identificador, cambios)
    print(mensaje)


def buscar(coleccion: str) -> None:
    '''
    Autor:
    buscar
    Solicita la clave primaria, busca el registro correspondiente y muestra sus datos
    en una tabla si existe.
    '''
    campo_clave = CLAVES_PRIMARIAS[coleccion]
    identificador = leer_entero(f"Ingrese {campo_clave}: ")
    if coleccion == "equipos":
        registro = crud_db.buscar_equipo(identificador)
    else:
        registro = crud_db.buscar(coleccion, identificador)
    if registro is None:
        print("No se encontró el registro.")
        return
    mostrar_tabla([registro], COLUMNAS[coleccion])


def listar_todos(coleccion: str) -> None:
    '''
    Autor:
    listar_todos
    Obtiene todos los registros de la colección indicada y los presenta en una tabla.
    Para equipos también resuelve los nombres de sus responsables y ubicaciones.
    '''
    if coleccion == "equipos":
        registros = crud_db.listar_equipos()
    else:
        registros = crud_db.listar(coleccion)
    mostrar_tabla(registros, COLUMNAS[coleccion])


def eliminar(coleccion: str) -> None:
    '''
    Autor:
    eliminar
    Solicita la clave primaria del registro que se desea eliminar y muestra
    el resultado informado por la capa de persistencia.
    '''
    campo_clave = CLAVES_PRIMARIAS[coleccion]
    identificador = leer_entero(f"Ingrese {campo_clave} a eliminar: ")
    eliminado, mensaje = crud_db.eliminar(coleccion, identificador)
    print(mensaje)
