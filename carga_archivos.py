"""Lectura y validación de formatos de importación de equipos."""
import csv
import json
import re
from pathlib import Path
import crud_db


def extraer_valor(texto: str, patron: str) -> str:
    '''
    Autor:
    extraer_valor
    Busca en un texto el patrón indicado y devuelve el primer grupo encontrado,
    sin espacios exteriores. Devuelve una cadena vacía si no hay coincidencia.
    '''
    coincidencia = re.search(patron, texto, re.IGNORECASE)
    return coincidencia.group(1).strip() if coincidencia else ""


def leer_txt(ruta: Path) -> list[dict]:
    '''
    Autor:
    leer_txt
    Lee un archivo TXT y extrae de su contenido los campos conocidos de un equipo.
    Devuelve los datos en forma de lista de registros sin convertir aún sus tipos.
    '''
    texto = ruta.read_text(encoding="utf-8", errors="replace")
    return [{
        "serial": extraer_valor(texto, r"SERIAL:([^|\s]+)"),
        "activo": extraer_valor(texto, r"NUMERO\^ACTIVO\^(\d+)"),
        "equipo": extraer_valor(texto, r"H\^([^\^|\r\n]+)\^"),
        "marca": extraer_valor(texto, r"\|MARCA\|([^|\r\n]+)") or ruta.parent.name,
        "ubicacion": extraer_valor(texto, r"UBICACION\|([0-9]+)"),
        "responsable": extraer_valor(texto, r"RESPONSABLE\|([0-9]+)"),
    }]


def leer_registros(ruta: Path) -> list[dict]:
    '''
    Autor:
    leer_registros
    Detecta el formato del archivo por su extensión y lee sus registros TXT, JSON o CSV.
    Devuelve los datos leídos como una lista de diccionarios.
    '''
    extension = ruta.suffix.lower()
    if extension == ".txt":
        return leer_txt(ruta)
    if extension == ".json":
        contenido = json.loads(ruta.read_text(encoding="utf-8-sig"))
        if isinstance(contenido, list):
            return contenido
        if isinstance(contenido, dict):
            return [contenido]
        raise ValueError("el JSON debe contener un objeto o una lista de objetos")
    with ruta.open(encoding="utf-8-sig", newline="") as archivo:
        return list(csv.DictReader(archivo))


def normalizar_equipo(registro: dict, ruta: Path) -> dict:
    '''
    Autor:
    normalizar_equipo
    Convierte los nombres alternativos de campos al esquema de equipos del proyecto
    y transforma los códigos numéricos a enteros. Devuelve el equipo normalizado.
    '''
    if not isinstance(registro, dict):
        raise ValueError("el registro debe ser un objeto JSON")
    return {
        "serial": str(registro.get("serial", "")).strip(),
        "numero_activo": int(registro.get("numero_activo", registro.get("activo"))),
        "nombre_equipo": str(registro.get("nombre_equipo", registro.get("equipo", ""))).strip(),
        "marca": str(registro.get("marca", ruta.parent.name)).strip(),
        "codigo_ubicacion": int(registro.get("codigo_ubicacion", registro.get("ubicacion"))),
        "codigo_responsable": int(registro.get("codigo_responsable", registro.get("responsable"))),
    }


def validar_relaciones_equipo(equipo: dict) -> None:
    '''
    Autor:
    validar_relaciones_equipo
    Comprueba que los códigos de ubicación y responsable del equipo existan.
    Genera ValueError con la lista de relaciones faltantes cuando alguna no existe.
    '''
    faltantes = []
    ubicacion = crud_db.buscar("ubicaciones", equipo["codigo_ubicacion"])
    if ubicacion is None:
        faltantes.append(f"ubicación {equipo['codigo_ubicacion']}")
    responsable = crud_db.buscar("responsables", equipo["codigo_responsable"])
    if responsable is None:
        faltantes.append(f"responsable {equipo['codigo_responsable']}")
    if faltantes:
        raise ValueError("no existen en MongoDB: " + " y ".join(faltantes) + ". Ejecute primero python seed_data.py")

def importar_equipos(carpeta: str) -> tuple[int, list[str]]:
    '''
    Autor:
    importar_equipos
    Recorre la carpeta y procesa los archivos TXT, JSON y CSV que encuentre.
    Inserta los equipos válidos y devuelve la cantidad importada junto con los avisos.
    '''
    raiz = Path(carpeta)
    avisos: list[str] = []
    cantidad = 0
    if not raiz.is_dir():
        return 0, [f"No existe la carpeta: {raiz}"]
    for ruta in sorted(raiz.rglob("*")):
        if not ruta.is_file() or ruta.suffix.lower() not in {".txt", ".json", ".csv"}:
            continue
        try:
            registros = leer_registros(ruta)
        except (OSError, csv.Error, json.JSONDecodeError, ValueError) as error:
            avisos.append(f"{ruta.name}: no se pudo leer ({error}).")
            continue
        for numero, registro in enumerate(registros, start=1):
            try:
                equipo = normalizar_equipo(registro, ruta)
                if not all(equipo[campo] for campo in ("serial", "nombre_equipo", "marca")):
                    raise ValueError("faltan campos de texto requeridos")
                validar_relaciones_equipo(equipo)
                insertado, mensaje = crud_db.insertar("equipos", equipo)
                if insertado:
                    cantidad += 1
                else:
                    avisos.append(f"{ruta.name}, registro {numero}: {mensaje}")
            except (TypeError, ValueError, KeyError) as error:
                avisos.append(f"{ruta.name}, registro {numero}: omitido ({error}).")
    return cantidad, avisos
