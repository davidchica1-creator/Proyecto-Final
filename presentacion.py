"""Funciones de formato y presentación de datos en consola."""
COLUMNAS = {
    "equipos": [("serial", "Serial"), ("numero_activo", "N.º activo"), ("nombre_equipo", "Equipo"), ("marca", "Marca"), ("ubicacion", "Ubicación"), ("responsable", "Responsable")],
    "responsables": [("codigo_responsable", "Código"), ("nombre", "Nombre"), ("apellido", "Apellido"), ("documento_identidad", "Documento de identidad"), ("cargo", "Cargo")],
    "ubicaciones": [("codigo_ubicacion", "Código"), ("nombre_ubicacion", "Ubicación"), ("piso", "Piso"), ("telefono", "Teléfono")],
}


def mostrar_tabla(registros: list[dict], columnas: list[tuple[str, str]]) -> None:
    '''
    Autor:
    mostrar_tabla
    Imprime los registros con las columnas indicadas y calcula el ancho necesario
    para alinear sus títulos y valores. Informa cuando la lista está vacía.
    '''
    if not registros:
        print("No hay registros para mostrar.")
        return
    anchos = [
        max([len(titulo)] + [len(str(registro.get(campo, ""))) for registro in registros])
        for campo, titulo in columnas
    ]
    print(" | ".join(columna[1].ljust(ancho) for columna, ancho in zip(columnas, anchos)))
    print("-+-".join("-" * ancho for ancho in anchos))
    for registro in registros:
        valores = [str(registro.get(columna[0], "")).ljust(ancho) for columna, ancho in zip(columnas, anchos)]
        print(" | ".join(valores))
