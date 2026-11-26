# Proyecto Final - Informática I (2026-II)
**Universidad de Antioquia – Facultad de Ingeniería (Bioingeniería)**  
**Porcentaje:** 20%  
**Fecha límite de entrega:** Viernes 4 de diciembre de 2026, 11:59 p.m.

---

## 1. Descripción General del Proyecto
Desarrollar una aplicación de consola tipo **CRUD** (*Create, Read, Update, Delete*) en Python para gestionar los equipos de infraestructura biomédica/hospitalaria de una IPS, sus responsables y sus ubicaciones. 

* **Entorno de ejecución:** Editor de Python a elección (VS Code, Jupyter, Spyder, etc.) con entrada/salida por consola.
* **Base de datos:** Alojada en la nube utilizando **MongoDB Atlas** (NoSQL), compuesta por tres colecciones relacionadas: `equipos`, `responsables` y `ubicaciones`.
* **Datos iniciales:** Las tres colecciones deben contar con registros ficticios pero coherentes cargados previamente para permitir consultas inmediatas.

---

## 2. Arquitectura y Modularización
El código debe estar organizado de manera modular y debidamente documentado:
1. **Script Principal:** Contiene la lógica de navegación de menús, la cabecera con los nombres de los 3 integrantes del grupo y comentarios descriptivos por bloques/secciones de código (no línea por línea).
2. **Módulo de Validación (`.py`):** Funciones importables que validan entradas numéricas mediante bloques `try/except`, solicitando corrección en caso de error.
3. **Módulo CRUD (`.py`):** Funciones importables para las operaciones de creación, consulta, actualización y eliminación (4 funciones por colección o funciones optimizadas reutilizables).
4. **Documentación (`help()`):** Todas las funciones en los módulos deben incluir *docstrings* claros para que puedan ser consultados mediante la función nativa `help()`.

---

## 3. Estructura de Datos y Colecciones (MongoDB Atlas)

### Colección: `equipos`
* `serial` (Texto)
* `numero_activo` (Numérico - *Parámetro de búsqueda para Actualizar, Buscar y Eliminar*)
* `nombre_equipo` (Texto)
* `marca` (Texto)
* `codigo_ubicacion` (Numérico - *Relacionado con `ubicaciones`*)
* `codigo_responsable` (Numérico - *Relacionado con `responsables`*)

### Colección: `responsables`
* `codigo_responsable` (Numérico)
* `nombre` (Texto)
* `apellido` (Texto)
* `documento_identidad` (Texto/Numérico)
* `cargo` (Texto)

### Colección: `ubicaciones`
* `codigo_ubicacion` (Numérico)
* `nombre_ubicacion` (Texto)
* `piso` (Numérico)
* `telefono` (Texto/Numérico)

---

## 4. Requerimientos Funcionales

### A. Navegación y Menús
* **Menú Principal:**
  1. Gestionar Equipos
  2. Gestionar Responsables
  3. Gestionar Ubicaciones
  4. Salir *(Única vía de terminación del programa)*
  * *Validación:* Cualquier opción inválida debe mostrar alerta de error y repetir el menú.
* **Submenús de Gestión:**
  * **Equipos:** Ingresar manual, Ingresar automático (carga masiva), Actualizar, Buscar, Ver todos, Eliminar, Volver al menú principal.
  * **Responsables y Ubicaciones:** Mismas opciones que equipos, **excepto** el ingreso automático.

### B. Reglas de Negocio Específicas
* **Relación al Crear Equipos:** Al solicitar el responsable y la ubicación, el sistema debe consultar la base de datos y desplegar las opciones disponibles en formato `Código - Nombre` (ej. `101 - Jorge Andrés Camacho` o `1234 - Unidad de Cuidados Intensivos #1`).
* **Consultas Múltiples (Joins):** Al mostrar la información de los equipos (individual o general), **no** se deben imprimir los códigos de responsable ni ubicación; se debe consultar las otras colecciones para mostrar los nombres correspondientes.
* **Presentación:** Todos los listados (equipos, responsables, ubicaciones) deben mostrarse de forma ordenada y legible en consola.
* **Carga Automática (Solo Equipos):** El sistema debe recorrer una carpeta llamada `equipos` y sus subcarpetas organizadas por marca, leyendo archivos `.txt`, `.json` y `.csv` según los modelos provistos, extrayendo únicamente los campos requeridos. (Los códigos de responsable y ubicación en estos archivos ya deben existir en la BD).

---

## 5. Reglas Críticas de Entrega
* **Grupos:** Estrictamente de **3 integrantes** del mismo grupo de clase, inscritos previamente en el Drive.
* **Formato de entrega:** Un único archivo comprimido (`.zip`, `.rar`, `.7z`) subido a Google Classroom por un solo integrante, incluyendo scripts (`.py`/`.ipynb`) y la carpeta `equipos` con los archivos de prueba.
* **Penalizaciones:**
  * **Error de ejecución:** Si el script falla al ejecutarse (sin importar el motivo), la nota máxima será **3.0**.
  * **Entrega tardía:** Después de las 11:59 p.m. del 4 de diciembre, la nota será **0.0**.
  * **Plagio:** Copia parcial o total implica **0.0** sin posibilidad de recuperación.

---
---

## 6. Rúbrica de Evaluación del Cumplimiento General

| Criterio | Excelente (5.0) | Aceptable (3.5 - 4.5) | Deficiente (1.0 - 3.0) | No Cumple (0.0) | Peso |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Conexión y Estructura en MongoDB Atlas** | Conecta sin fallos a MongoDB Atlas. Existen las 3 colecciones con datos iniciales coherentes y estructura exacta según especificaciones. | Conecta a Atlas y tiene las 3 colecciones, pero algunos datos iniciales son poco coherentes o falta algún campo menor. | Problemas intermitentes de conexión, colecciones incompletas o datos sin sentido (letras aleatorias). | No utiliza MongoDB Atlas o la base de datos está vacía/inaccesible. | **15%** |
| **2. Menús, Navegación y Validaciones (`try/except`)** | Menú principal y submenús funcionan en bucle controlado. Todas las entradas numéricas y opciones de menú están validadas con `try/except` desde un módulo externo. | Los menús funcionan, pero falta validar algún campo numérico específico o alguna validación está en el script principal y no en el módulo. | El programa se detiene ante entradas inválidas (ej. letras en campos numéricos) o los menús no permiten regresar correctamente. | No hay estructura de menús funcional ni manejo de excepciones. | **15%** |
| **3. Operaciones CRUD (Responsables y Ubicaciones)** | Implementa Crear, Ver (ordenado), Actualizar y Eliminar para ambas colecciones mediante funciones importadas, sin opción de carga automática. | Las operaciones CRUD funcionan, pero la visualización no está ordenada o falta alguna validación en actualización/eliminación. | Faltan operaciones CRUD en alguna de las dos colecciones o no se usan funciones importadas. | No implementa el CRUD para responsables ni ubicaciones. | **15%** |
| **4. CRUD de Equipos y Consultas Relacionadas** | Implementa CRUD completo por número de activo. Al crear lista responsables/ubicaciones disponibles; al consultar muestra nombres en lugar de códigos (consulta múltiple). | El CRUD funciona, pero al crear no lista las opciones disponibles o al mostrar los equipos imprime los códigos en vez de los nombres relacionados. | Faltan operaciones del CRUD de equipos o no utiliza el número de activo como parámetro de búsqueda. | No implementa el CRUD de equipos. | **20%** |
| **5. Carga Automática de Archivos (`.txt`, `.json`, `.csv`)** | Lee correctamente la carpeta `equipos` y sus subcarpetas por marca, procesando los 3 formatos y extrayendo solo los datos requeridos hacia MongoDB. | Lee 2 de los 3 formatos de archivo o presenta fallos menores al navegar por las subcarpetas de marcas. | Solo lee un formato de archivo o extrae información errónea/incompleta hacia la base de datos. | No implementa la carga automática de archivos. | **20%** |
| **6. Modularización, Documentación y Entrega** | Código dividido en script principal y módulos `.py`. Todas las funciones soportan `help()`, secciones comentadas, cabecera con 3 autores y entrega completa en `.zip`. | Código modularizado, pero faltan *docstrings* en algunas funciones o comentarios por sección en el script principal. | Todo el código está en un solo archivo (sin módulos) o la documentación es inexistente/línea por línea. | No cumple con las normas de entrega (grupo distinto de 3, archivos faltantes) o hay plagio. | **15%** |

> **Nota sobre ejecución:** *De acuerdo con las directrices del curso, si el programa arroja cualquier error en tiempo de ejecución durante la revisión, la calificación final del trabajo quedará limitada a una nota máxima de **3.0**, independientemente del puntaje obtenido en los criterios anteriores.*