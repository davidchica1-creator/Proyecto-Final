"""Lectura y escritura de los archivos locales TXT, JSON y CSV."""
import csv
import json
from pathlib import Path

from persistencia.configuracion import RAIZ_PROYECTO

CARPETA_DATOS = RAIZ_PROYECTO / "datos_locales"
ARCHIVOS = {
    "equipos": CARPETA_DATOS / "equipos.txt",
    "responsables": CARPETA_DATOS / "responsables.json",
    "ubicaciones": CARPETA_DATOS / "ubicaciones.csv",
}
CLAVES = {
    "equipos": "numero_activo",
    "responsables": "codigo_responsable",
    "ubicaciones": "codigo_ubicacion",
}
CAMPOS_CSV = {
    "ubicaciones": ["codigo_ubicacion", "nombre_ubicacion", "piso", "telefono"],
}


def guardar_archivo(nombre: str, registros: list[dict]) -> None:
    '''
    Autor:
    guardar_archivo
    Escribe todos los registros de una colección en su archivo TXT, JSON o CSV.
    Usa un archivo temporal y lo reemplaza al terminar para evitar archivos parciales.
    '''
    ruta = ARCHIVOS[nombre]
    ruta.parent.mkdir(parents=True, exist_ok=True)
    temporal = ruta.with_suffix(ruta.suffix + ".tmp")
    if ruta.suffix == ".json":
        temporal.write_text(
            json.dumps(registros, ensure_ascii=False, indent=2, default=str) + "\n",
            encoding="utf-8",
        )
    elif ruta.suffix == ".csv":
        with temporal.open("w", encoding="utf-8", newline="") as archivo:
            escritor = csv.DictWriter(
                archivo,
                fieldnames=CAMPOS_CSV[nombre],
                extrasaction="ignore",
            )
            escritor.writeheader()
            escritor.writerows(registros)
    else:
        temporal.write_text(
            "".join(json.dumps(registro, ensure_ascii=False, default=str) + "\n" for registro in registros),
            encoding="utf-8",
        )
    temporal.replace(ruta)


def leer_archivo(nombre: str) -> list[dict]:
    '''
    Autor:
    leer_archivo
    Lee los registros de una colección desde su archivo local.
    Devuelve una lista vacía si el archivo todavía no existe.
    '''
    ruta = ARCHIVOS[nombre]
    if not ruta.exists():
        return []
    try:
        if ruta.suffix == ".json":
            registros = json.loads(ruta.read_text(encoding="utf-8"))
            if not isinstance(registros, list) or not all(isinstance(item, dict) for item in registros):
                raise ValueError("se esperaba una lista de objetos JSON")
            return registros
        if ruta.suffix == ".csv":
            with ruta.open(encoding="utf-8-sig", newline="") as archivo:
                registros = list(csv.DictReader(archivo))
            for registro in registros:
                registro["codigo_ubicacion"] = int(registro["codigo_ubicacion"])
                registro["piso"] = int(registro["piso"])
            return registros
        registros = [
            json.loads(linea)
            for linea in ruta.read_text(encoding="utf-8").splitlines()
            if linea.strip()
        ]
        if not all(isinstance(item, dict) for item in registros):
            raise ValueError("se esperaba un objeto JSON por línea")
        return registros
    except (OSError, UnicodeError, csv.Error, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        raise ValueError(
            f"El archivo local {ruta.name} está dañado o tiene un formato inválido: {error}. "
            "Se conserva sin modificar; repárelo o restaure una copia de seguridad."
        ) from error
