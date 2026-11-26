"""Casos de uso CRUD que coordinan formularios, datos y presentación."""
from pathlib import Path
import crud_db
from carga_archivos import importar_equipos
from formularios import capturar_cambios, crear_documento
from presentacion import COLUMNAS, mostrar_tabla
from validaciones import leer_entero

CLAVES_PRIMARIAS = {"equipos": "numero_activo", "responsables": "codigo_responsable", "ubicaciones": "codigo_ubicacion"}


def crear(coleccion: str) -> None:
    """Captura e inserta un registro. Args: coleccion. Returns: None."""
    _, mensaje = crud_db.insertar(coleccion, crear_documento(coleccion))
    print(mensaje)


def actualizar(coleccion: str) -> None:
    """Edita un registro existente. Args: coleccion. Returns: None."""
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
    _, mensaje = crud_db.actualizar(coleccion, identificador, cambios)
    print(mensaje)


def buscar(coleccion: str) -> None:
    """Busca un registro por su clave. Args: coleccion. Returns: None."""
    campo_clave = CLAVES_PRIMARIAS[coleccion]
    identificador = leer_entero(f"Ingrese {campo_clave}: ")
    registro = crud_db.buscar_equipo(identificador) if coleccion == "equipos" else crud_db.buscar(coleccion, identificador)
    if registro is None:
        print("No se encontró el registro.")
        return
    mostrar_tabla([registro], COLUMNAS[coleccion])


def listar_todos(coleccion: str) -> None:
    """Lista todos los registros. Args: coleccion. Returns: None."""
    registros = crud_db.listar_equipos() if coleccion == "equipos" else crud_db.listar(coleccion)
    mostrar_tabla(registros, COLUMNAS[coleccion])


def eliminar(coleccion: str) -> None:
    """Elimina registro por clave. Args: coleccion. Returns: None."""
    campo_clave = CLAVES_PRIMARIAS[coleccion]
    identificador = leer_entero(f"Ingrese {campo_clave} a eliminar: ")
    _, mensaje = crud_db.eliminar(coleccion, identificador)
    print(mensaje)


def cargar_equipos_desde_archivos() -> None:
    """Carga equipos desde el directorio equipos del proyecto. Returns: None."""
    carpeta = Path(__file__).resolve().parent / "equipos"
    cantidad, avisos = importar_equipos(str(carpeta))
    print(f"Equipos importados: {cantidad}")
    for aviso in avisos:
        print(f"- {aviso}")
