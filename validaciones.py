"""Validación y captura segura de entradas de consola."""


def leer_texto(mensaje: str, permitir_vacio: bool = False) -> str:
    """Solicita texto. Args: mensaje y permitir_vacio. Returns: texto ingresado."""
    while True:
        valor = input(f"\n{mensaje}").strip()
        if valor or permitir_vacio:
            return valor
        print("El campo no puede quedar vacío.")


def leer_entero(mensaje: str, minimo: int | None = None) -> int:
    """Solicita un entero. Args: mensaje y mínimo. Returns: entero validado."""
    while True:
        try:
            valor = int(input(f"\n{mensaje}").strip())
            if minimo is None or valor >= minimo:
                return valor
            print(f"Ingrese un número igual o mayor que {minimo}.")
        except ValueError:
            print("Entrada inválida: ingrese un número entero.")


def leer_entero_opcional(mensaje: str, minimo: int | None = None) -> int | None:
    """Lee un entero opcional; vacío conserva el dato actual. Args: mensaje y mínimo."""
    while True:
        entrada = input(f"\n{mensaje}").strip()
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
    """Lee una opción permitida. Args: mensaje y opciones. Returns: opción válida."""
    while True:
        opcion = leer_entero(mensaje)
        if opcion in opciones:
            return opcion
        print("Opción inválida. Intente nuevamente.")
