"""Persistencia alternativa en archivos locales TXT, JSON y CSV."""
import csv
import json
from pathlib import Path

from carga_archivos import _leer_registros, _normalizar

RAIZ = Path(__file__).resolve().parent
CARPETA_DATOS = RAIZ / "datos_locales"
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


def _guardar(nombre: str, registros: list[dict]) -> None:
    """Escribe la colección en su archivo local. Args: nombre y registros."""
    ruta = ARCHIVOS[nombre]
    ruta.parent.mkdir(parents=True, exist_ok=True)
    temporal = ruta.with_suffix(ruta.suffix + ".tmp")
    if ruta.suffix == ".json":
        temporal.write_text(json.dumps(registros, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    elif ruta.suffix == ".csv":
        with temporal.open("w", encoding="utf-8", newline="") as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=CAMPOS_CSV[nombre])
            escritor.writeheader()
            escritor.writerows(registros)
    else:
        temporal.write_text(
            "".join(json.dumps(registro, ensure_ascii=False) + "\n" for registro in registros),
            encoding="utf-8",
        )
    temporal.replace(ruta)


def _leer(nombre: str) -> list[dict]:
    """Lee una colección desde su archivo. Args: nombre. Returns: registros."""
    ruta = ARCHIVOS[nombre]
    if not ruta.exists():
        return []
    if ruta.suffix == ".json":
        return json.loads(ruta.read_text(encoding="utf-8"))
    if ruta.suffix == ".csv":
        with ruta.open(encoding="utf-8-sig", newline="") as archivo:
            registros = list(csv.DictReader(archivo))
        for registro in registros:
            registro["codigo_ubicacion"] = int(registro["codigo_ubicacion"])
            registro["piso"] = int(registro["piso"])
        return registros
    return [json.loads(line) for line in ruta.read_text(encoding="utf-8").splitlines() if line.strip()]


def inicializar() -> None:
    """Crea la persistencia local inicial desde los archivos de semilla del proyecto."""
    CARPETA_DATOS.mkdir(parents=True, exist_ok=True)
    if not ARCHIVOS["responsables"].exists():
        datos = json.loads((RAIZ / "datos_iniciales" / "responsables.json").read_text(encoding="utf-8"))
        _guardar("responsables", datos)
    if not ARCHIVOS["ubicaciones"].exists():
        datos = json.loads((RAIZ / "datos_iniciales" / "ubicaciones.json").read_text(encoding="utf-8"))
        _guardar("ubicaciones", datos)
    if not ARCHIVOS["equipos"].exists():
        equipos = []
        for ruta in sorted((RAIZ / "equipos").rglob("*")):
            if ruta.is_file() and ruta.suffix.lower() in {".txt", ".json", ".csv"}:
                for registro in _leer_registros(ruta):
                    equipos.append(_normalizar(registro, ruta))
        _guardar("equipos", equipos)


def guardar_todo(datos: dict[str, list[dict]]) -> None:
    """Reemplaza los archivos locales con una copia de las colecciones recibidas."""
    for nombre in ARCHIVOS:
        _guardar(nombre, datos.get(nombre, []))


def listar(nombre: str) -> list[dict]:
    """Devuelve una colección ordenada. Args: nombre. Returns: registros."""
    campo = CLAVES[nombre]
    return sorted(_leer(nombre), key=lambda registro: registro[campo])


def buscar(nombre: str, identificador: int) -> dict | None:
    """Busca un registro por su clave. Args: nombre e identificador."""
    campo = CLAVES[nombre]
    return next((r for r in _leer(nombre) if r.get(campo) == identificador), None)


def listar_opciones(nombre: str, campos: list[str]) -> list[dict]:
    """Lista solo los campos requeridos. Args: nombre y campos."""
    return [{campo: registro[campo] for campo in campos if campo in registro} for registro in listar(nombre)]


def insertar(nombre: str, documento: dict) -> tuple[bool, str]:
    """Inserta un registro y lo guarda localmente. Args: nombre y documento."""
    registros = _leer(nombre)
    campo = CLAVES[nombre]
    if any(registro.get(campo) == documento[campo] for registro in registros):
        return False, f"Ya existe un valor para {campo}."
    registros.append(documento)
    _guardar(nombre, registros)
    return True, "Registro guardado en el equipo."


def actualizar(nombre: str, identificador: int, cambios: dict) -> tuple[bool, str]:
    """Actualiza y guarda un registro local. Args: nombre, identificador y cambios."""
    campo = CLAVES[nombre]
    registros = _leer(nombre)
    for registro in registros:
        if registro.get(campo) == identificador:
            registro.update(cambios)
            _guardar(nombre, registros)
            return True, "Registro actualizado en el equipo."
    return False, "No se encontró el registro."


def eliminar(nombre: str, identificador: int) -> tuple[bool, str]:
    """Elimina y guarda la colección local. Args: nombre e identificador."""
    campo = CLAVES[nombre]
    registros = _leer(nombre)
    restantes = [registro for registro in registros if registro.get(campo) != identificador]
    if len(restantes) == len(registros):
        return False, "No se encontró el registro."
    _guardar(nombre, restantes)
    return True, "Registro eliminado del equipo."
