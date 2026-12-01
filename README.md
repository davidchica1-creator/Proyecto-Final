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

1. Instale Python 3.10 o superior.
2. Abra una terminal en la raíz del proyecto y cree un entorno virtual: `python -m venv .venv`.
3. Active el entorno virtual en PowerShell: `.\.venv\Scripts\Activate.ps1`. En macOS o Linux, use `source .venv/bin/activate`.
4. Instale las dependencias dentro del entorno virtual: `python -m pip install -r requirements.txt`. No las instale en el Python global; si usa una instalación administrada por `uv`, puede crear el entorno con `uv venv .venv` y luego instalar con `uv pip install --python .venv\Scripts\python.exe -r requirements.txt`.
5. En VS Code, seleccione el intérprete `.venv\Scripts\python.exe` mediante **Python: Select Interpreter**. Así el editor ejecutará el proyecto con las dependencias instaladas en ese entorno.
6. Asegúrese de que exista un archivo `.env` en la raíz del proyecto con la variable `MONGODB_URI` y el URI de conexión a MongoDB, por ejemplo: `MONGODB_URI=mongodb+srv://<usuario>:<contraseña>@<cluster>/...`. `persistencia/configuracion.py` lee esta variable directamente del archivo; no se requiere `python-dotenv`. No comparta el `.env` ni lo incluya en el ZIP.
7. Ejecute `python seed_data.py` para cargar los responsables y ubicaciones desde `datos_iniciales/responsables.json` y `datos_iniciales/ubicaciones.json`, y luego importar los equipos desde los archivos `.txt`, `.json` y `.csv` de `equipos/`.
8. Ejecute `python main.py` para iniciar la aplicación. Si MongoDB no está disponible, se usarán los archivos de `datos_locales/`.

Si PowerShell bloquea la activación del entorno virtual, puede ejecutar directamente `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` y `.\.venv\Scripts\python.exe main.py` sin activarlo.

La base se llama `ips_infraestructura`. Los códigos de responsables y ubicaciones de los catálogos coinciden con las referencias de los archivos dentro de `equipos/`. La carga conserva los registros existentes y agrega solo los faltantes; si el número de activo ya existe, lo informa sin duplicarlo.

Al iniciar, la aplicación sincroniza una copia local en `datos_locales/`: equipos en `equipos.txt` (JSON por línea), responsables en `responsables.json` y ubicaciones en `ubicaciones.csv`. Si MongoDB no está disponible, usa esos archivos como almacenamiento para las operaciones CRUD. Cuando MongoDB está disponible, las operaciones exitosas se guardan también en la copia local.

## Archivo de entrega ZIP

Al preparar el ZIP, excluya `.env` y `.venv` para no incluir credenciales ni el entorno local. El archivo `.env` se necesita en la raíz del proyecto para ejecutarlo localmente; quien reciba una copia del proyecto debe configurar su propio URI.
