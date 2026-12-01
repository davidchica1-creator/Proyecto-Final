"""Coordina operaciones de MongoDB y almacenamiento local."""
from persistencia.configuracion import CLAVES_PRIMARIAS
from persistencia import mongodb
from persistencia.almacenamiento_local import inicializacion as almacenamiento_inicial
from persistencia.almacenamiento_local import operaciones as almacenamiento_local

MODO_LOCAL = False


def usar_persistencia_local() -> None:
    '''
    Autor:
    usar_persistencia_local
    Inicializa los archivos locales y activa el modo de almacenamiento local.
    '''
    global MODO_LOCAL
    almacenamiento_inicial.inicializar()
    MODO_LOCAL = True


def esta_en_modo_local() -> bool:
    '''
    Autor:
    esta_en_modo_local
    Informa si las operaciones están usando los archivos locales en lugar de MongoDB.
    '''
    return MODO_LOCAL


def sincronizar_persistencia_local() -> None:
    '''
    Autor:
    sincronizar_persistencia_local
    Copia las colecciones actuales de MongoDB a los archivos de almacenamiento local.
    '''
    almacenamiento_inicial.guardar_todo(
        {nombre: listar(nombre) for nombre in CLAVES_PRIMARIAS}
    )


def listar(nombre: str) -> list[dict]:
    '''
    Autor:
    listar
    Devuelve los registros de una colección desde el almacenamiento actualmente activo.
    '''
    if MODO_LOCAL:
        return almacenamiento_local.listar(nombre)
    return mongodb.listar(nombre)


def buscar(nombre: str, identificador: int) -> dict | None:
    '''
    Autor:
    buscar
    Busca un registro por su clave en el almacenamiento actualmente activo.
    Devuelve el registro encontrado o None si no existe.
    '''
    if MODO_LOCAL:
        return almacenamiento_local.buscar(nombre, identificador)
    return mongodb.buscar(nombre, identificador)


def insertar(nombre: str, documento: dict) -> tuple[bool, str]:
    '''
    Autor:
    insertar
    Guarda un documento en MongoDB o en archivos locales según el modo activo.
    Devuelve un indicador de éxito y el mensaje de resultado.
    '''
    if MODO_LOCAL:
        return almacenamiento_local.insertar(nombre, documento)
    return mongodb.insertar(nombre, documento)


def actualizar(nombre: str, identificador: int, cambios: dict) -> tuple[bool, str]:
    '''
    Autor:
    actualizar
    Actualiza un registro en el almacenamiento seleccionado y devuelve su resultado.
    '''
    if MODO_LOCAL:
        return almacenamiento_local.actualizar(nombre, identificador, cambios)
    return mongodb.actualizar(nombre, identificador, cambios)


def eliminar(nombre: str, identificador: int) -> tuple[bool, str]:
    '''
    Autor:
    eliminar
    Evita eliminar responsables o ubicaciones en uso y delega la operación al
    almacenamiento activo. Devuelve el resultado y un mensaje.
    '''
    campos_relacionados = {
        "responsables": "codigo_responsable",
        "ubicaciones": "codigo_ubicacion",
    }
    campo_relacionado = campos_relacionados.get(nombre)
    if campo_relacionado and any(
        equipo.get(campo_relacionado) == identificador for equipo in listar("equipos")
    ):
        etiqueta = "responsable" if nombre == "responsables" else "ubicación"
        return False, f"No se puede eliminar: hay equipos que usan esta {etiqueta}."
    if MODO_LOCAL:
        return almacenamiento_local.eliminar(nombre, identificador)
    return mongodb.eliminar(nombre, identificador)


def listar_opciones(nombre: str, campos: list[str]) -> list[dict]:
    '''
    Autor:
    listar_opciones
    Devuelve de la colección indicada solo los campos necesarios para un formulario.
    '''
    if MODO_LOCAL:
        return almacenamiento_local.listar_opciones(nombre, campos)
    return mongodb.listar_opciones(nombre, campos)
