"""Diseño de formularios y captura de entidades del sistema."""
import crud_db
from validaciones.entradas import leer_entrada, leer_entero, leer_entero_opcional, leer_texto


def seleccionar_relacion(coleccion: str) -> int:
    '''
    Autor:
    seleccionar_relacion
    Lista los códigos y nombres disponibles en la colección relacionada y solicita
    un código válido. Devuelve el código seleccionado.
    '''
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
    instruccion = (
        "Seleccione un responsable escribiendo el código de la lista: "
        if coleccion == "responsables"
        else "Seleccione una ubicación escribiendo el código de la lista: "
    )
    while True:
        codigo = leer_entero(instruccion)
        if codigo in codigos_validos:
            return codigo
        print("Código inexistente; elija uno de la lista.")


def leer_codigo_nuevo(coleccion: str, etiqueta: str) -> int:
    '''
    Autor:
    leer_codigo_nuevo
    Pide un código positivo y consulta la colección para comprobar que no esté ocupado.
    Repite la solicitud mientras el código ya exista y devuelve el primero disponible.
    '''
    while True:
        codigo = leer_entero(f"{etiqueta}: ", 1)
        if crud_db.buscar(coleccion, codigo) is None:
            return codigo
        print(f"El código {codigo} ya existe. Ingrese uno diferente.")


def crear_documento(coleccion: str) -> dict:
    '''
    Autor:
    crear_documento
    Captura los datos requeridos para crear un equipo, responsable o ubicación.
    Verifica primero que la clave primaria sea nueva y devuelve el documento completo.
    '''
    if coleccion == "equipos":
        return {
            "numero_activo": leer_codigo_nuevo("equipos", "Número activo"),
            "serial": leer_texto("Serial: "),
            "nombre_equipo": leer_texto("Nombre del equipo: "),
            "marca": leer_texto("Marca: "),
            "codigo_ubicacion": seleccionar_relacion("ubicaciones"),
            "codigo_responsable": seleccionar_relacion("responsables"),
        }
    if coleccion == "responsables":
        return {
            "codigo_responsable": leer_codigo_nuevo("responsables", "Código del responsable"),
            "nombre": leer_texto("Nombre: "),
            "apellido": leer_texto("Apellido: "),
            "documento_identidad": leer_texto("Documento: "),
            "cargo": leer_texto("Cargo: "),
        }
    return {
        "codigo_ubicacion": leer_codigo_nuevo("ubicaciones", "Código de ubicación"),
        "nombre_ubicacion": leer_texto("Nombre de ubicación: "),
        "piso": leer_entero("Piso: ", 0),
        "telefono": leer_texto("Teléfono: "),
    }


def capturar_campos_texto(campos: list[tuple[str, str]], actual: dict) -> dict:
    '''
    Autor:
    capturar_campos_texto
    Recorre los campos de texto configurados y solicita los valores nuevos.
    Omite los campos vacíos para conservar los valores actuales y devuelve los cambios.
    '''
    cambios = {}
    for nombre_campo, etiqueta in campos:
        valor_actual = actual.get(nombre_campo, "")
        valor = leer_texto(f"{etiqueta} [{valor_actual}]: ", permitir_vacio=True)
        if valor:
            cambios[nombre_campo] = valor
    return cambios


def capturar_cambios(coleccion: str, actual: dict) -> dict:
    '''
    Autor:
    capturar_cambios
    Solicita las modificaciones disponibles para el tipo de registro indicado.
    En equipos permite cambiar también las relaciones; en ubicaciones permite cambiar el piso.
    Devuelve únicamente los campos que el usuario desea actualizar.
    '''
    if coleccion == "equipos":
        cambios = capturar_campos_texto(
            [("serial", "Serial"), ("nombre_equipo", "Nombre del equipo"), ("marca", "Marca")],
            actual,
        )
        if leer_entrada("\n¿Cambiar ubicación? (s/N): ").strip().lower() == "s":
            cambios["codigo_ubicacion"] = seleccionar_relacion("ubicaciones")
        if leer_entrada("\n¿Cambiar responsable? (s/N): ").strip().lower() == "s":
            cambios["codigo_responsable"] = seleccionar_relacion("responsables")
        return cambios
    campos = (
        [("nombre", "Nombre"), ("apellido", "Apellido"), ("documento_identidad", "Documento de identidad"), ("cargo", "Cargo")]
        if coleccion == "responsables"
        else [("nombre_ubicacion", "Nombre"), ("telefono", "Teléfono")]
    )
    cambios = capturar_campos_texto(campos, actual)
    if coleccion == "ubicaciones":
        piso = leer_entero_opcional(
            f"Piso [{actual.get('piso', '')}] (Enter para conservar): ", minimo=0
        )
        if piso is not None:
            cambios["piso"] = piso
    return cambios
