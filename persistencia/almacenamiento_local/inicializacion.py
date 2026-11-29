"""Creación y sincronización inicial de los archivos de persistencia local."""
import json

from persistencia.configuracion import RAIZ_PROYECTO
from persistencia.almacenamiento_local.archivos import ARCHIVOS, CARPETA_DATOS, guardar_archivo


def inicializar() -> None:
    '''
    Autor:
    inicializar
    Crea la carpeta local y prepara los archivos de responsables, ubicaciones y equipos
    desde los datos iniciales cuando todavía no existen.
    '''
    from carga_archivos import leer_registros, normalizar_equipo

    CARPETA_DATOS.mkdir(parents=True, exist_ok=True)
    if not ARCHIVOS["responsables"].exists():
        datos = json.loads((RAIZ_PROYECTO / "datos_iniciales" / "responsables.json").read_text(encoding="utf-8"))
        guardar_archivo("responsables", datos)
    if not ARCHIVOS["ubicaciones"].exists():
        datos = json.loads((RAIZ_PROYECTO / "datos_iniciales" / "ubicaciones.json").read_text(encoding="utf-8"))
        guardar_archivo("ubicaciones", datos)
    if not ARCHIVOS["equipos"].exists():
        equipos = []
        carpeta_equipos = RAIZ_PROYECTO / "equipos"
        for ruta in sorted(carpeta_equipos.rglob("*")):
            if ruta.is_file() and ruta.suffix.lower() in {".txt", ".json", ".csv"}:
                for registro in leer_registros(ruta):
                    equipos.append(normalizar_equipo(registro, ruta))
        guardar_archivo("equipos", equipos)


def guardar_todo(datos: dict[str, list[dict]]) -> None:
    '''
    Autor:
    guardar_todo
    Reemplaza el contenido de cada archivo local con los registros de la colección
    correspondiente recibidos en el diccionario.
    '''
    for nombre in ARCHIVOS:
        guardar_archivo(nombre, datos.get(nombre, []))
