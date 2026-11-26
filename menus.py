"""Menús y navegación de la aplicación de consola."""
import crud_db
from operaciones import actualizar, buscar, cargar_equipos_desde_archivos, crear, eliminar, listar_todos
from validaciones import leer_opcion

COLECCIONES_POR_OPCION = {1: "equipos", 2: "responsables", 3: "ubicaciones"}


def mostrar_menu_principal() -> None:
    """Imprime las opciones principales, una por línea. Returns: None."""
    print("\n===== MENÚ PRINCIPAL =====")
    print("1. Gestionar equipos")
    print("2. Gestionar responsables")
    print("3. Gestionar ubicaciones")
    print("4. Salir")


def mostrar_menu_equipos() -> None:
    """Imprime las opciones de equipos, una por línea. Returns: None."""
    print("\n===== GESTIÓN DE EQUIPOS =====")
    print("1. Ingresar equipo manualmente")
    print("2. Ingresar equipos desde archivos")
    print("3. Actualizar equipo")
    print("4. Buscar equipo")
    print("5. Ver todos los equipos")
    print("6. Eliminar equipo")
    print("7. Volver al menú principal")


def mostrar_menu_entidad(nombre: str) -> None:
    """Imprime opciones CRUD de una entidad. Args: nombre. Returns: None."""
    print(f"\n===== GESTIÓN DE {nombre.upper()} =====")
    print("1. Ingresar registro")
    print("2. Actualizar registro")
    print("3. Buscar registro")
    print("4. Ver todos los registros")
    print("5. Eliminar registro")
    print("6. Volver al menú principal")


def ejecutar_opcion_entidad(coleccion: str, opcion: int) -> None:
    """Despacha opción CRUD. Args: coleccion y opcion. Returns: None."""
    acciones = {1: crear, 2: actualizar, 3: buscar, 4: listar_todos, 5: eliminar}
    acciones[opcion](coleccion)


def ejecutar_menu_entidad(coleccion: str) -> None:
    """Mantiene el menú de una colección activo. Args: coleccion. Returns: None."""
    while True:
        mostrar_menu_entidad(coleccion)
        opcion = leer_opcion("Seleccione una opción: ", (1, 2, 3, 4, 5, 6))
        if opcion == 6:
            return
        try:
            ejecutar_opcion_entidad(coleccion, opcion)
        except (ValueError, RuntimeError, OSError) as error:
            print(f"No se pudo completar la operación: {error}")


def ejecutar_menu_equipos() -> None:
    """Mantiene el menú de equipos activo. Returns: None."""
    acciones = {1: lambda: crear("equipos"), 2: cargar_equipos_desde_archivos,
                3: lambda: actualizar("equipos"), 4: lambda: buscar("equipos"),
                5: lambda: listar_todos("equipos"), 6: lambda: eliminar("equipos")}
    while True:
        mostrar_menu_equipos()
        opcion = leer_opcion("Seleccione una opción: ", (1, 2, 3, 4, 5, 6, 7))
        if opcion == 7:
            return
        try:
            acciones[opcion]()
        except (ValueError, RuntimeError, OSError) as error:
            print(f"No se pudo completar la operación: {error}")


def ejecutar_menu_principal() -> None:
    """Conecta la base y dirige al menú requerido. Returns: None."""
    try:
        import persistencia_local

        persistencia_local.inicializar()
        try:
            crud_db.conectar()
            crud_db.sincronizar_persistencia_local()
            print("Conectado con MongoDB; se mantendrá una copia local de los cambios.")
        except RuntimeError:
            crud_db.usar_persistencia_local()
            print("MongoDB no está disponible. Se usará la persistencia local en datos_locales.")
        while True:
            mostrar_menu_principal()
            opcion = leer_opcion("Seleccione una opción: ", (1, 2, 3, 4))
            if opcion == 4:
                print("Hasta luego.")
                return
            coleccion = COLECCIONES_POR_OPCION[opcion]
            if coleccion == "equipos":
                ejecutar_menu_equipos()
            else:
                ejecutar_menu_entidad(coleccion)
    except (RuntimeError, OSError, ValueError, KeyError) as error:
        print(f"No se pudo iniciar la persistencia: {error}")
    finally:
        crud_db.cerrar_conexion()
