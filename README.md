# Gestión de infraestructura de una IPS

Aplicación de consola modular para gestionar equipos, responsables y ubicaciones en MongoDB Atlas.

## Módulos

- `main.py`: punto de entrada que inicia el menú.
- `menus.py`: muestra opciones y coordina la navegación.
- `operaciones.py`: coordina casos de uso CRUD e importación.
- `formularios.py`: captura datos y valida relaciones.
- `presentacion.py`: imprime tablas.
- `validaciones.py`: lectura segura de entradas.
- `crud_db.py`: conexión Atlas y persistencia CRUD.
- `carga_archivos.py`: interpreta y valida archivos TXT, JSON y CSV.
- `seed_data.py`: inserta datos ficticios relacionados.
- `datos_iniciales/`: archivos JSON con los catálogos de responsables y ubicaciones.
- `persistencia_local.py`: guarda una copia local de los registros.
- `datos_locales/`: datos editables generados automáticamente en TXT, JSON y CSV.
- `equipos/`: ejemplos clasificados por marca.

Cada módulo se mantiene por debajo de 200 líneas para facilitar su lectura.

## Instalación y ejecución

1. Instale Python 3.10 o superior.
2. Abra una terminal en la raíz del proyecto y cree/active un entorno virtual (recomendado): `python -m venv .venv` y luego `.\.venv\Scripts\Activate.ps1` en PowerShell.
3. Instale las dependencias: `python -m pip install -r requirements.txt`.
4. Asegúrese de que el archivo `.env` esté en la raíz del proyecto y contenga `MONGODB_URI` con el URI de conexión a MongoDB. `crud_db.py` carga esa variable automáticamente al iniciar. No comparta el archivo `.env`.
5. Ejecute `python seed_data.py` para cargar los responsables y ubicaciones desde `datos_iniciales/responsables.json` y `datos_iniciales/ubicaciones.json`, y luego importar los equipos directamente de los archivos `.txt`, `.json` y `.csv` de `equipos/`.
6. Ejecute `python main.py` para iniciar la aplicación.

La base se llama `ips_infraestructura`. Los códigos de responsables y ubicaciones de los catálogos coinciden con las referencias de los archivos dentro de `equipos/`. La carga conserva los registros existentes y agrega solo los faltantes; si el número de activo ya existe, lo informa sin duplicarlo.

Al iniciar, la aplicación sincroniza una copia local en `datos_locales/`: equipos en `equipos.txt` (JSON por línea), responsables en `responsables.json` y ubicaciones en `ubicaciones.csv`. Si MongoDB no está disponible, usa esos archivos como almacenamiento para las operaciones CRUD. Cuando MongoDB está disponible, las operaciones exitosas se guardan también en la copia local.

## Archivo de entrega ZIP

Al preparar el ZIP, excluya `.env` y `.venv` para no incluir credenciales ni el entorno local. El archivo `.env` se necesita en la raíz del proyecto para ejecutarlo localmente; quien reciba una copia del proyecto debe configurar su propio URI.
