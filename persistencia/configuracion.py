"""Configuración compartida por los distintos medios de persistencia."""
from pathlib import Path

RAIZ_PROYECTO = Path(__file__).resolve().parent.parent
NOMBRE_BASE_DATOS = "ips_infraestructura"
CLAVES_PRIMARIAS = {
    "equipos": "numero_activo",
    "responsables": "codigo_responsable",
    "ubicaciones": "codigo_ubicacion",
}


def leer_uri_mongodb(ruta: Path | None = None) -> str:
    '''
    Autor:
    leer_uri_mongodb
    Lee directamente del archivo .env el valor de MONGODB_URI.
    Devuelve una cadena vacía si no existe el archivo o no contiene esa variable.
    '''
    ruta_configuracion = ruta or RAIZ_PROYECTO / ".env"
    try:
        lineas = ruta_configuracion.read_text(encoding="utf-8").splitlines()
    except OSError:
        return ""

    for linea in lineas:
        linea = linea.strip()
        if not linea or linea.startswith("#") or "=" not in linea:
            continue
        clave, valor = linea.split("=", 1)
        if clave.strip() != "MONGODB_URI":
            continue
        valor = valor.strip()
        if len(valor) >= 2 and valor[0] == valor[-1] and valor.startswith(("'", '"')):
            valor = valor[1:-1]
        return valor
    return ""


MONGODB_URI = leer_uri_mongodb()
