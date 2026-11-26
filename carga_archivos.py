"""Lectura y validación de formatos de importación de equipos."""
import csv
import json
import re
from pathlib import Path
import crud_db


def _extraer(texto: str, patron: str) -> str:
    """Extrae el primer grupo coincidente. Args: texto, patron. Returns: valor o vacío."""
    coincidencia = re.search(patron, texto, re.IGNORECASE)
    return coincidencia.group(1).strip() if coincidencia else ""


def _leer_txt(ruta: Path) -> list[dict]:
    """Interpreta segmentos del TXT clínico. Args: ruta. Returns: registros leídos."""
    texto = ruta.read_text(encoding="utf-8", errors="replace")
    return [{
        "serial": _extraer(texto, r"SERIAL:([^|\s]+)"),
        "activo": _extraer(texto, r"NUMERO\^ACTIVO\^(\d+)"),
        "equipo": _extraer(texto, r"H\^([^\^|\r\n]+)\^"),
        "marca": _extraer(texto, r"\|MARCA\|([^|\r\n]+)") or ruta.parent.name,
        "ubicacion": _extraer(texto, r"UBICACION\|([0-9]+)"),
        "responsable": _extraer(texto, r"RESPONSABLE\|([0-9]+)"),
    }]


def _leer_registros(ruta: Path) -> list[dict]:
    """Lee un archivo TXT, JSON o CSV. Args: ruta. Returns: registros normalizados."""
    extension = ruta.suffix.lower()
    if extension == ".txt":
        return _leer_txt(ruta)
    if extension == ".json":
        contenido = json.loads(ruta.read_text(encoding="utf-8-sig"))
        return contenido if isinstance(contenido, list) else [contenido]
    with ruta.open(encoding="utf-8-sig", newline="") as archivo:
        return list(csv.DictReader(archivo))


def _normalizar(registro: dict, ruta: Path) -> dict:
    """Aplica nombres de campo y tipos del esquema. Args: registro, ruta. Returns: equipo."""
    return {
        "serial": str(registro.get("serial", "")).strip(),
        "numero_activo": int(registro.get("numero_activo", registro.get("activo"))),
        "nombre_equipo": str(registro.get("nombre_equipo", registro.get("equipo", ""))).strip(),
        "marca": str(registro.get("marca", ruta.parent.name)).strip(),
        "codigo_ubicacion": int(registro.get("codigo_ubicacion", registro.get("ubicacion"))),
        "codigo_responsable": int(registro.get("codigo_responsable", registro.get("responsable"))),
    }


def _validar_relaciones(equipo: dict) -> None:
    """Informa todas las relaciones faltantes. Args: equipo. Raises: ValueError con faltantes."""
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
    """Recorre archivos admitidos e importa registros válidos. Args: carpeta. Returns: cantidad y avisos."""
    raiz = Path(carpeta)
    avisos: list[str] = []
    cantidad = 0
    if not raiz.is_dir():
        return 0, [f"No existe la carpeta: {raiz}"]
    for ruta in sorted(raiz.rglob("*")):
        if not ruta.is_file() or ruta.suffix.lower() not in {".txt", ".json", ".csv"}:
            continue
        try:
            registros = _leer_registros(ruta)
        except (OSError, csv.Error, json.JSONDecodeError, ValueError) as error:
            avisos.append(f"{ruta.name}: no se pudo leer ({error}).")
            continue
        for numero, registro in enumerate(registros, start=1):
            try:
                equipo = _normalizar(registro, ruta)
                if not all(equipo[campo] for campo in ("serial", "nombre_equipo", "marca")):
                    raise ValueError("faltan campos de texto requeridos")
                _validar_relaciones(equipo)
                insertado, mensaje = crud_db.insertar("equipos", equipo)
                if insertado:
                    cantidad += 1
                else:
                    avisos.append(f"{ruta.name}, registro {numero}: {mensaje}")
            except (TypeError, ValueError, KeyError) as error:
                avisos.append(f"{ruta.name}, registro {numero}: omitido ({error}).")
    return cantidad, avisos
