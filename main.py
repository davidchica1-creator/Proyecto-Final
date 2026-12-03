"""Punto de entrada de la aplicación."""

# Importaciones
from menus.principal import ejecutar_menu_principal


# Función principal

def main() -> None:
    '''
    Autor:
    main
    Inicia la interfaz de consola llamando al menú principal de la aplicación.
    '''
    ejecutar_menu_principal()


# Punto de entrada
if __name__ == "__main__":
    main()
