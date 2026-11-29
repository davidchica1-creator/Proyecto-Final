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
2. Abra una terminal en la raíz del proyecto e instale las dependencias: `python -m pip install -r requirements.txt`.
3. Asegúrese de que el archivo `.env` esté en la raíz del proyecto y contenga `MONGODB_URI` con el URI de conexión a MongoDB. `crud_db.py` lee directamente esa URI del archivo. No comparta el archivo `.env`.
4. Ejecute `python seed_data.py` para cargar los responsables y ubicaciones desde `datos_iniciales/responsables.json` y `datos_iniciales/ubicaciones.json`, y luego importar los equipos directamente de los archivos `.txt`, `.json` y `.csv` de `equipos/`.
5. Ejecute `python main.py` para iniciar la aplicación.

La base se llama `ips_infraestructura`. Los códigos de responsables y ubicaciones de los catálogos coinciden con las referencias de los archivos dentro de `equipos/`. La carga conserva los registros existentes y agrega solo los faltantes; si el número de activo ya existe, lo informa sin duplicarlo.

Al iniciar, la aplicación sincroniza una copia local en `datos_locales/`: equipos en `equipos.txt` (JSON por línea), responsables en `responsables.json` y ubicaciones en `ubicaciones.csv`. Si MongoDB no está disponible, usa esos archivos como almacenamiento para las operaciones CRUD. Cuando MongoDB está disponible, las operaciones exitosas se guardan también en la copia local.

## Archivo de entrega ZIP

Al preparar el ZIP, excluya `.env` y `.venv` para no incluir credenciales ni el entorno local. El archivo `.env` se necesita en la raíz del proyecto para ejecutarlo localmente; quien reciba una copia del proyecto debe configurar su propio URI.
