"""Interfaz sencilla para acceder a los servicios del paquete persistencia."""
from persistencia.configuracion import (
    CLAVES_PRIMARIAS,
    MONGODB_URI,
    NOMBRE_BASE_DATOS,
    leer_uri_mongodb,
)
from persistencia.conexion import cerrar_conexion, conectar, obtener_coleccion
from persistencia.consultas import buscar_equipo, listar_equipos
from persistencia.servicio import (
    actualizar,
    buscar,
    eliminar,
    esta_en_modo_local,
    insertar,
    listar,
    listar_opciones,
    sincronizar_persistencia_local,
    usar_persistencia_local,
)
