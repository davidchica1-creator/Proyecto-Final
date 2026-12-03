# Cabecera e integrantes del grupo.
# 1. ____________________________________
# 2. ____________________________________
# 3. ____________________________________


# Gestión de infraestructura de una IPS

Aplicación de consola modular para gestionar equipos, responsables y ubicaciones en MongoDB Atlas.

## Módulos

- `main.py`: punto de entrada que inicia el menú.
- `menus/`: paquete con un módulo para cada menú.
  - `principal.py`: inicio y navegación entre menús.
  - `equipos.py`, `responsables.py` y `ubicaciones.py`: opciones de cada entidad.
- `operaciones/`: paquete con los casos de uso de la aplicación.
  - `registros.py`: creación, búsqueda, actualización, listado y eliminación.
  - `equipos.py`: importación de equipos desde archivos.
- `validaciones/`: paquete con la lectura y validación de entradas de consola.
  - `entradas.py`: lectura de texto, números y opciones del menú.
- `formularios.py`: captura datos y valida relaciones.
- `presentacion.py`: imprime tablas.
- `crud_db.py`: interfaz sencilla para las operaciones de persistencia.
- `persistencia/`: paquete que separa configuración, conexión, operaciones MongoDB,
  consultas de equipos y almacenamiento local.
- `persistencia/conexion.py`: conexión con MongoDB Atlas.
- `persistencia/mongodb.py`: consultas y operaciones CRUD en MongoDB.
- `persistencia/servicio.py`: selección del almacenamiento y coordinación de operaciones.
- `persistencia/almacenamiento_local/`: lectura, escritura, inicialización y CRUD de los archivos locales.
- `persistencia/consultas.py`: búsqueda de equipos y resolución de sus responsables y ubicaciones.
- `carga_archivos.py`: interpreta y valida archivos TXT, JSON y CSV.
- `seed_data.py`: inserta datos ficticios relacionados.
- `datos_iniciales/`: archivos JSON con los catálogos de responsables y ubicaciones.
- `datos_locales/`: datos editables generados automáticamente en TXT, JSON y CSV.
- `equipos/`: ejemplos clasificados por marca.

Cada módulo se mantiene por debajo de 200 líneas para facilitar su lectura.

## Instalación y ejecución

1. Instale Python 3.10 o superior desde [python.org](https://www.python.org/downloads/). En Windows, marque la opción para agregar Python al `PATH` durante la instalación.
2. Abra una terminal en la carpeta raíz del proyecto e instale PyMongo:

   ```powershell
   python -m pip install pymongo
   ```

   También puede instalarlo con `python -m pip install -r requirements.txt`.
3. Cree o edite el archivo `.env` en la raíz del proyecto y coloque la URI de su propia base de datos MongoDB Atlas:

   ```text
   MONGODB_URI=mongodb+srv://<usuario>:<contraseña>@<cluster>/...
   ```

   Reemplace los valores de ejemplo por los datos de su cuenta. La base de datos utilizada por el proyecto se llama `ips_infraestructura`. No comparta el archivo `.env` ni lo incluya en el ZIP.
4. Con una conexión a internet disponible y la URI configurada, ejecute la carga inicial:

   ```powershell
   python seed_data.py
   ```

   Este paso carga responsables y ubicaciones desde `datos_iniciales/` e importa los equipos desde `equipos/`. La carga conserva los registros existentes y agrega solo los faltantes; si un número de activo ya existe, lo informa sin duplicarlo.
5. Inicie la aplicación:

   ```powershell
   python main.py
   ```

Al iniciar, la aplicación mantiene una copia local en `datos_locales/`. MongoDB requiere PyMongo, una URI válida y acceso a internet para ejecutar `seed_data.py` y trabajar con la base de datos.
## Archivo de entrega ZIP

Al preparar el ZIP, excluya `.env` para no incluir credenciales. El archivo `.env` se necesita en la raíz del proyecto para ejecutarlo localmente; quien reciba una copia del proyecto debe configurar su propio URI.



