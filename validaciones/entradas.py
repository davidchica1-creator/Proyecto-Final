"""Validación y captura segura de entradas de consola."""


class EntradaFinalizada(Exception):
    """Indica que la entrada de consola se cerró y la aplicación debe salir."""


def leer_entrada(mensaje: str) -> str:
    """Lee una línea y convierte el cierre de entrada en una salida controlada."""
    try:
        return input(mensaje)
    except EOFError as error:
        raise EntradaFinalizada from error


def leer_texto(mensaje: str, permitir_vacio: bool = False) -> str:
    '''
    Autor:
    leer_texto
    Solicita texto por consola y repite la pregunta si queda vacío cuando no se permite.
    Devuelve la entrada sin espacios al inicio ni al final.
    '''
    while True:
        valor = leer_entrada(f"\n{mensaje}").strip()
        if valor or permitir_vacio:
            return valor
        print("El campo no puede quedar vacío.")


def leer_entero(mensaje: str, minimo: int | None = None) -> int:
    '''
    Autor:
    leer_entero
    Solicita un número entero y vuelve a preguntar si la entrada no es válida
    o si queda por debajo del mínimo configurado. Devuelve el entero validado.
    '''
    while True:
        try:
            valor = int(leer_entrada(f"\n{mensaje}").strip())
            if minimo is None or valor >= minimo:
                return valor
            print(f"Ingrese un número igual o mayor que {minimo}.")
        except ValueError:
            print("Entrada inválida: ingrese un número entero.")


def leer_entero_opcional(mensaje: str, minimo: int | None = None) -> int | None:
    '''
    Autor:
    leer_entero_opcional
    Solicita un entero validado o permite dejar la entrada vacía para conservar el valor.
    Devuelve el entero ingresado o None si se dejó vacío.
    '''
    while True:
        entrada = leer_entrada(f"\n{mensaje}").strip()
        if not entrada:
            return None
        try:
            valor = int(entrada)
            if minimo is None or valor >= minimo:
                return valor
            print(f"Ingrese un número igual o mayor que {minimo}.")
        except ValueError:
            print("Entrada inválida: ingrese un número entero.")


def leer_opcion(mensaje: str, opciones: tuple[int, ...]) -> int:
    '''
    Autor:
    leer_opcion
    Solicita un número hasta que corresponda a una de las opciones permitidas.
    Devuelve la opción elegida y validada.
    '''
    while True:
        opcion = leer_entero(mensaje)
        if opcion in opciones:
            return opcion
        print("Opción inválida. Intente nuevamente.")
