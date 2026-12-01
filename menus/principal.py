"""Muestra el menú principal y abre el menú seleccionado."""
import crud_db
from persistencia.almacenamiento_local import inicializacion as almacenamiento_inicial
from validaciones.entradas import EntradaFinalizada, leer_opcion

from menus.equipos import ejecutar_menu_equipos
from menus.responsables import ejecutar_menu_responsables
from menus.ubicaciones import ejecutar_menu_ubicaciones


def mostrar_menu_principal() -> None:
    '''
    Autor:
    mostrar_menu_principal
    Imprime las opciones para gestionar equipos, responsables o ubicaciones,
    además de la opción para salir de la aplicación.
    '''
    print("\n===== MENÚ PRINCIPAL =====")
    print("1. Gestionar equipos")
    print("2. Gestionar responsables")
    print("3. Gestionar ubicaciones")
    print("4. Salir")


def ejecutar_menu_principal() -> None:
    '''
    Autor:
    ejecutar_menu_principal
    Prepara la persistencia, muestra el menú principal y abre el menú elegido.
    Si MongoDB no está disponible, inicia el almacenamiento con archivos locales.
    '''
    try:
        almacenamiento_inicial.inicializar()
        try:
            crud_db.conectar()
            crud_db.sincronizar_persistencia_local()
            print("Conectado con MongoDB.")
        except RuntimeError:
            crud_db.usar_persistencia_local()
            print("MongoDB no está disponible. Se usará la persistencia local en datos_locales.")

        while True:
            mostrar_menu_principal()
            opcion = leer_opcion("Seleccione una opción: ", (1, 2, 3, 4))

            if opcion == 1:
                ejecutar_menu_equipos()
            elif opcion == 2:
                ejecutar_menu_responsables()
            elif opcion == 3:
                ejecutar_menu_ubicaciones()
            elif opcion == 4:
                print("Hasta luego.")
                return
    except EntradaFinalizada:
        print("La entrada se cerró. Hasta luego.")
    except Exception as error:
        print(f"No se pudo iniciar la aplicación ({type(error).__name__}): {error}")
    finally:
        crud_db.cerrar_conexion()
