"""Creación y sincronización inicial de los archivos de persistencia local."""
import csv
import json

from persistencia.configuracion import RAIZ_PROYECTO
from persistencia.almacenamiento_local.archivos import (
    ARCHIVOS,
    CARPETA_DATOS,
    guardar_archivo,
    leer_archivo,
)

ESQUEMAS_CATALOGOS = {
    "responsables": (
        {"codigo_responsable", "nombre", "apellido", "documento_identidad", "cargo"},
        ("codigo_responsable",),
    ),
    "ubicaciones": (
        {"codigo_ubicacion", "nombre_ubicacion", "piso", "telefono"},
        ("codigo_ubicacion", "piso"),
    ),
}


def _leer_catalogo_inicial(nombre: str) -> list[dict]:
    """Lee los registros válidos de un catálogo inicial JSON."""
    ruta = RAIZ_PROYECTO / "datos_iniciales" / f"{nombre}.json"
    try:
        datos = json.loads(ruta.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as error:
        print(f"Aviso: no se pudo leer {ruta.name}; se iniciará sin esos registros ({error}).")
        return []
    if not isinstance(datos, list):
        print(f"Aviso: {ruta.name} debe contener una lista; se omitió el catálogo.")
        return []

    campos_requeridos, campos_numericos = ESQUEMAS_CATALOGOS[nombre]
    validos = []
    for numero, registro in enumerate(datos, start=1):
        if not isinstance(registro, dict) or not campos_requeridos.issubset(registro):
            print(f"Aviso: {ruta.name}, registro {numero}: objeto inválido o incompleto; omitido.")
            continue
        try:
            for campo in campos_numericos:
                registro[campo] = int(registro[campo])
        except (TypeError, ValueError):
            print(f"Aviso: {ruta.name}, registro {numero}: campos numéricos inválidos; omitido.")
            continue
        validos.append(registro)
    return validos


def _respaldar_archivo_danado(nombre: str) -> None:
    """Aparta el archivo local inválido sin reemplazar respaldos anteriores."""
    ruta = ARCHIVOS[nombre]
    respaldo = ruta.with_suffix(ruta.suffix + ".corrupto")
    consecutivo = 1
    while respaldo.exists():
        respaldo = ruta.with_suffix(ruta.suffix + f".corrupto.{consecutivo}")
        consecutivo += 1
    ruta.replace(respaldo)
    print(
        f"Aviso: {ruta.name} estaba dañado y se conservó en {respaldo.name}; "
        "se reconstruirá desde los datos iniciales disponibles."
    )


def inicializar() -> None:
    '''
    Autor:
    inicializar
    Crea la carpeta local y prepara los archivos de responsables, ubicaciones y equipos
    desde los datos iniciales cuando todavía no existen.
    '''
    from carga_archivos import leer_registros, normalizar_equipo

    CARPETA_DATOS.mkdir(parents=True, exist_ok=True)
    for nombre, ruta in ARCHIVOS.items():
        if ruta.exists():
            try:
                leer_archivo(nombre)
            except ValueError:
                _respaldar_archivo_danado(nombre)

    if not ARCHIVOS["responsables"].exists():
        guardar_archivo("responsables", _leer_catalogo_inicial("responsables"))
    if not ARCHIVOS["ubicaciones"].exists():
        guardar_archivo("ubicaciones", _leer_catalogo_inicial("ubicaciones"))
    if not ARCHIVOS["equipos"].exists():
        equipos = []
        carpeta_equipos = RAIZ_PROYECTO / "equipos"
        for ruta in sorted(carpeta_equipos.rglob("*")):
            if not ruta.is_file() or ruta.suffix.lower() not in {".txt", ".json", ".csv"}:
                continue
            try:
                registros = leer_registros(ruta)
            except (OSError, csv.Error, ValueError) as error:
                print(f"Aviso: {ruta.name}: archivo omitido ({error}).")
                continue
            for numero, registro in enumerate(registros, start=1):
                try:
                    equipo = normalizar_equipo(registro, ruta)
                    if not all(equipo[campo] for campo in ("serial", "nombre_equipo", "marca")):
                        raise ValueError("faltan campos de texto requeridos")
                    equipos.append(equipo)
                except (TypeError, ValueError, KeyError) as error:
                    print(f"Aviso: {ruta.name}, registro {numero}: omitido ({error}).")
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
