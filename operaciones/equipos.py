"""Casos de uso relacionados con la importación de equipos."""
from pathlib import Path

from carga_archivos import importar_equipos


def cargar_equipos_desde_archivos() -> None:
    '''
    Autor:
    cargar_equipos_desde_archivos
    Importa los equipos contenidos en archivos compatibles de la carpeta equipos.
    Informa cuántos registros se cargaron y muestra los avisos de importación.
    '''
    carpeta_equipos = Path(__file__).resolve().parent.parent / "equipos"
    cantidad, avisos = importar_equipos(str(carpeta_equipos))
    print(f"Equipos importados: {cantidad}")
    for aviso in avisos:
        print(f"- {aviso}")
