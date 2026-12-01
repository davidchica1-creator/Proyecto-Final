"""Muestra y ejecuta las opciones del menú de equipos."""
from operaciones.equipos import cargar_equipos_desde_archivos
from operaciones.registros import actualizar, buscar, crear, eliminar, listar_todos
from validaciones.entradas import EntradaFinalizada, leer_opcion


def mostrar_menu_equipos() -> None:
    '''
    Autor:
    mostrar_menu_equipos
    Imprime las operaciones disponibles para equipos y la opción para volver
    al menú principal.
    '''
    print("\n===== GESTIÓN DE EQUIPOS =====")
    print("1. Ingresar equipo manualmente")
    print("2. Ingresar equipos desde archivos")
    print("3. Actualizar equipo")
    print("4. Buscar equipo")
    print("5. Ver todos los equipos")
    print("6. Eliminar equipo")
    print("7. Volver al menú principal")


def ejecutar_menu_equipos() -> None:
    '''
    Autor:
    ejecutar_menu_equipos
    Mantiene abierto el menú de equipos y llama a la operación correspondiente
    según la opción elegida. Vuelve al menú principal cuando se solicita.
    '''
    while True:
        mostrar_menu_equipos()
        opcion = leer_opcion("Seleccione una opción: ", (1, 2, 3, 4, 5, 6, 7))

        if opcion == 7:
            return

        try:
            if opcion == 1:
                crear("equipos")
            elif opcion == 2:
                cargar_equipos_desde_archivos()
            elif opcion == 3:
                actualizar("equipos")
            elif opcion == 4:
                buscar("equipos")
            elif opcion == 5:
                listar_todos("equipos")
            elif opcion == 6:
                eliminar("equipos")
        except EntradaFinalizada:
            raise
        except Exception as error:
            print(f"No se pudo completar la operación ({type(error).__name__}): {error}")
