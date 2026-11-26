"""Conexión y operaciones de persistencia para MongoDB Atlas."""
import os
from pathlib import Path
from dotenv import load_dotenv
from typing import Any
from pymongo import ASCENDING, MongoClient
from pymongo.errors import DuplicateKeyError, PyMongoError

load_dotenv(Path(__file__).resolve().parent / ".env")
MONGODB_URI = os.getenv("MONGODB_URI", "")  # Configurada en el archivo .env de la raíz
NOMBRE_BASE_DATOS = "ips_infraestructura"
CLAVES_PRIMARIAS = {"equipos": "numero_activo", "responsables": "codigo_responsable", "ubicaciones": "codigo_ubicacion"}
_cliente: MongoClient | None = None
_base_datos: Any = None
MODO_LOCAL = False


def usar_persistencia_local() -> None:
    """Activa la persistencia local y crea sus archivos iniciales si faltan."""
    global MODO_LOCAL
    import persistencia_local

    persistencia_local.inicializar()
    MODO_LOCAL = True


def esta_en_modo_local() -> bool:
    """Indica si las operaciones usan los archivos locales."""
    return MODO_LOCAL


def sincronizar_persistencia_local() -> None:
    """Copia las colecciones actuales de MongoDB a los archivos locales."""
    import persistencia_local

    persistencia_local.guardar_todo({nombre: listar(nombre) for nombre in CLAVES_PRIMARIAS})


def conectar() -> Any:
    """Conecta con Atlas y crea índices únicos. Returns: base de datos. Raises: RuntimeError ante errores de conexión."""
    global _cliente, _base_datos
    if _base_datos is not None:
        return _base_datos
    if not MONGODB_URI:
        raise RuntimeError("Defina la variable de entorno MONGODB_URI con su URI de Atlas.")
    try:
        _cliente = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=7000)
        _cliente.admin.command("ping")
        _base_datos = _cliente[NOMBRE_BASE_DATOS]
        for nombre, campo in CLAVES_PRIMARIAS.items():
            _base_datos[nombre].create_index([(campo, ASCENDING)], unique=True)
        return _base_datos
    except PyMongoError as error:
        cerrar_conexion()
        raise RuntimeError(f"No fue posible conectar con MongoDB: {error}") from error


def cerrar_conexion() -> None:
    """Cierra el cliente MongoDB activo. Returns: None."""
    global _cliente, _base_datos
    if _cliente is not None:
        _cliente.close()
    _cliente = _base_datos = None


def _coleccion(nombre: str) -> Any:
    """Obtiene una colección permitida. Args: nombre. Returns: colección MongoDB."""
    if nombre not in CLAVES_PRIMARIAS:
        raise ValueError(f"Colección desconocida: {nombre}")
    return conectar()[nombre]


def listar(nombre: str) -> list[dict]:
    """Lista documentos por clave primaria. Args: nombre. Returns: lista sin _id."""
    if MODO_LOCAL:
        import persistencia_local
        return persistencia_local.listar(nombre)
    campo = CLAVES_PRIMARIAS[nombre]
    try:
        return list(_coleccion(nombre).find({}, {"_id": 0}).sort(campo, ASCENDING))
    except PyMongoError as error:
        raise RuntimeError(f"No fue posible listar {nombre} en MongoDB: {error}") from error


def buscar(nombre: str, identificador: int) -> dict | None:
    """Busca por clave. Args: nombre, identificador. Returns: documento o None."""
    if MODO_LOCAL:
        import persistencia_local
        return persistencia_local.buscar(nombre, identificador)
    campo = CLAVES_PRIMARIAS[nombre]
    try:
        return _coleccion(nombre).find_one({campo: identificador}, {"_id": 0})
    except PyMongoError as error:
        raise RuntimeError(f"No fue posible buscar en {nombre} en MongoDB: {error}") from error


def insertar(nombre: str, documento: dict) -> tuple[bool, str]:
    """Inserta documento. Args: nombre, documento. Returns: éxito y mensaje."""
    if MODO_LOCAL:
        import persistencia_local
        return persistencia_local.insertar(nombre, documento)
    import persistencia_local
    try:
        _coleccion(nombre).insert_one(documento)
        _reflejar_cambio_local(lambda: persistencia_local.insertar(nombre, documento))
        return True, "Registro guardado correctamente."
    except DuplicateKeyError:
        return False, f"Ya existe un valor para {CLAVES_PRIMARIAS[nombre]}."
    except PyMongoError as error:
        return False, f"No se pudo guardar: {error}"


def actualizar(nombre: str, identificador: int, cambios: dict) -> tuple[bool, str]:
    """Actualiza documento. Args: nombre, identificador, cambios. Returns: estado y mensaje."""
    if MODO_LOCAL:
        import persistencia_local
        return persistencia_local.actualizar(nombre, identificador, cambios)
    import persistencia_local
    try:
        resultado = _coleccion(nombre).update_one(
            {CLAVES_PRIMARIAS[nombre]: identificador}, {"$set": cambios}
        )
        if resultado.matched_count:
            _reflejar_cambio_local(
                lambda: persistencia_local.actualizar(nombre, identificador, cambios)
            )
            return True, "Registro actualizado correctamente."
        return False, "No se encontró el registro."
    except PyMongoError as error:
        raise RuntimeError(f"No fue posible actualizar en {nombre} en MongoDB: {error}") from error


def eliminar(nombre: str, identificador: int) -> tuple[bool, str]:
    """Elimina documento. Args: nombre, identificador. Returns: estado y mensaje."""
    if MODO_LOCAL:
        import persistencia_local
        return persistencia_local.eliminar(nombre, identificador)
    import persistencia_local
    try:
        resultado = _coleccion(nombre).delete_one({CLAVES_PRIMARIAS[nombre]: identificador})
        if resultado.deleted_count:
            _reflejar_cambio_local(
                lambda: persistencia_local.eliminar(nombre, identificador)
            )
            return True, "Registro eliminado correctamente."
        return False, "No se encontró el registro."
    except PyMongoError as error:
        raise RuntimeError(f"No fue posible eliminar en {nombre} en MongoDB: {error}") from error


def listar_opciones(nombre: str, campos: list[str]) -> list[dict]:
    """Lista los campos requeridos. Args: nombre, campos. Returns: opciones ordenadas."""
    if MODO_LOCAL:
        import persistencia_local
        return persistencia_local.listar_opciones(nombre, campos)
    proyeccion = {"_id": 0, **{campo: 1 for campo in campos}}
    try:
        return list(_coleccion(nombre).find({}, proyeccion).sort(campos[0], ASCENDING))
    except PyMongoError as error:
        raise RuntimeError(f"No fue posible listar {nombre} en MongoDB: {error}") from error


def _reflejar_cambio_local(guardar: Any) -> None:
    """Guarda localmente un cambio remoto sin ocultar fallos del espejo."""
    import persistencia_local

    try:
        if not persistencia_local.CARPETA_DATOS.exists():
            persistencia_local.inicializar()
        resultado = guardar()
        if isinstance(resultado, tuple) and resultado and resultado[0] is False:
            raise ValueError(resultado[1])
    except (OSError, ValueError, KeyError) as error:
        raise RuntimeError(f"MongoDB guardó el cambio, pero falló la copia local: {error}") from error


def _resolver_relaciones(equipo: dict) -> dict:
    """Agrega nombres legibles a un equipo. Args: equipo. Returns: equipo enriquecido."""
    responsable = buscar("responsables", equipo["codigo_responsable"])
    ubicacion = buscar("ubicaciones", equipo["codigo_ubicacion"])
    nombre_responsable = f"{responsable['nombre']} {responsable['apellido']}" if responsable else "No encontrado"
    nombre_ubicacion = ubicacion["nombre_ubicacion"] if ubicacion else "No encontrada"
    return {**equipo, "responsable": nombre_responsable, "ubicacion": nombre_ubicacion}


def buscar_equipo(numero_activo: int) -> dict | None:
    """Busca equipo por activo. Args: numero_activo. Returns: equipo legible o None."""
    equipo = buscar("equipos", numero_activo)
    return _resolver_relaciones(equipo) if equipo else None


def listar_equipos() -> list[dict]:
    """Lista equipos y resuelve relaciones. Returns: equipos legibles."""
    return [_resolver_relaciones(equipo) for equipo in listar("equipos")]
