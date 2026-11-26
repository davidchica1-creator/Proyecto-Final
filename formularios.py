"""Diseño de formularios y captura de entidades del sistema."""
import crud_db
from validaciones import leer_entero, leer_entero_opcional, leer_texto


def seleccionar_relacion(coleccion: str) -> int:
    """Muestra opciones y solicita un código existente. Args: coleccion. Returns: código."""
    if coleccion == "responsables":
        campos = ["codigo_responsable", "nombre", "apellido"]
        campo_codigo = "codigo_responsable"
    else:
        campos = ["codigo_ubicacion", "nombre_ubicacion"]
        campo_codigo = "codigo_ubicacion"
    opciones = crud_db.listar_opciones(coleccion, campos)
    if not opciones:
        raise ValueError(f"No hay {coleccion}; cree primero un registro.")
    for opcion in opciones:
        nombre = opcion.get("nombre", opcion.get("nombre_ubicacion", ""))
        apellido = f" {opcion['apellido']}" if "apellido" in opcion else ""
        print(f"{opcion[campo_codigo]} - {nombre}{apellido}")
    codigos_validos = {opcion[campo_codigo] for opcion in opciones}
    while True:
        codigo = leer_entero("Seleccione un código de la lista: ")
        if codigo in codigos_validos:
            return codigo
        print("Código inexistente; elija uno de la lista.")


def crear_documento(coleccion: str) -> dict:
    """Captura los campos de una nueva entidad. Args: coleccion. Returns: documento."""
    if coleccion == "equipos":
        return {
            "serial": leer_texto("Serial: "),
            "numero_activo": leer_entero("Número activo: ", 1),
            "nombre_equipo": leer_texto("Nombre del equipo: "),
            "marca": leer_texto("Marca: "),
            "codigo_ubicacion": seleccionar_relacion("ubicaciones"),
            "codigo_responsable": seleccionar_relacion("responsables"),
        }
    if coleccion == "responsables":
        return {
            "codigo_responsable": leer_entero("Código del responsable: ", 1),
            "nombre": leer_texto("Nombre: "),
            "apellido": leer_texto("Apellido: "),
            "documento_identidad": leer_texto("Documento: "),
            "cargo": leer_texto("Cargo: "),
        }
    return {
        "codigo_ubicacion": leer_entero("Código de ubicación: ", 1),
        "nombre_ubicacion": leer_texto("Nombre de ubicación: "),
        "piso": leer_entero("Piso: ", 0),
        "telefono": leer_texto("Teléfono: "),
    }


def _capturar_campos_texto(campos: list[tuple[str, str]], actual: dict) -> dict:
    """Solicita cambios en campos de texto. Args: campos y actual. Returns: cambios."""
    cambios = {}
    for nombre_campo, etiqueta in campos:
        valor_actual = actual.get(nombre_campo, "")
        valor = leer_texto(f"{etiqueta} [{valor_actual}]: ", permitir_vacio=True)
        if valor:
            cambios[nombre_campo] = valor
    return cambios


def capturar_cambios(coleccion: str, actual: dict) -> dict:
    """Solicita campos que se actualizarán. Args: colección y documento actual. Returns: cambios."""
    if coleccion == "equipos":
        cambios = _capturar_campos_texto(
            [("serial", "Serial"), ("nombre_equipo", "Nombre del equipo"), ("marca", "Marca")],
            actual,
        )
        if input("\n¿Cambiar ubicación? (s/N): ").strip().lower() == "s":
            cambios["codigo_ubicacion"] = seleccionar_relacion("ubicaciones")
        if input("\n¿Cambiar responsable? (s/N): ").strip().lower() == "s":
            cambios["codigo_responsable"] = seleccionar_relacion("responsables")
        return cambios
    campos = (
        [("nombre", "Nombre"), ("apellido", "Apellido"), ("documento_identidad", "Documento de identidad"), ("cargo", "Cargo")]
        if coleccion == "responsables"
        else [("nombre_ubicacion", "Nombre"), ("telefono", "Teléfono")]
    )
    cambios = _capturar_campos_texto(campos, actual)
    if coleccion == "ubicaciones":
        piso = leer_entero_opcional(
            f"Piso [{actual.get('piso', '')}] (Enter para conservar): ", minimo=0
        )
        if piso is not None:
            cambios["piso"] = piso
    return cambios
