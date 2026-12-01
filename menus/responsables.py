"""Muestra y ejecuta las opciones del menú de responsables."""
from operaciones.registros import actualizar, buscar, crear, eliminar, listar_todos
from validaciones.entradas import EntradaFinalizada, leer_opcion


def mostrar_menu_responsables() -> None:
    '''
    Autor:
    mostrar_menu_responsables
    Imprime las operaciones disponibles para responsables y la opción para volver
    al menú principal.
    '''
    print("\n===== GESTIÓN DE RESPONSABLES =====")
    print("1. Ingresar registro")
    print("2. Actualizar registro")
    print("3. Buscar registro")
    print("4. Ver todos los registros")
    print("5. Eliminar registro")
    print("6. Volver al menú principal")


def ejecutar_menu_responsables() -> None:
    '''
    Autor:
    ejecutar_menu_responsables
    Mantiene abierto el menú de responsables y ejecuta la operación elegida
    hasta que la persona decida volver al menú principal.
    '''
    while True:
        mostrar_menu_responsables()
        opcion = leer_opcion("Seleccione una opción: ", (1, 2, 3, 4, 5, 6))

        if opcion == 6:
            return

        try:
            if opcion == 1:
                crear("responsables")
            elif opcion == 2:
                actualizar("responsables")
            elif opcion == 3:
                buscar("responsables")
            elif opcion == 4:
                listar_todos("responsables")
            elif opcion == 5:
                eliminar("responsables")
        except EntradaFinalizada:
            raise
        except Exception as error:
            print(f"No se pudo completar la operación ({type(error).__name__}): {error}")
