
## Descripción

Aplicación Python para la Lección 5 que ejecuta tareas I/O-bound de manera concurrente.  
Realiza peticiones HTTP y lectura de archivos con **timeout**, **reintentos con backoff** y **procesamiento concurrente** usando `ThreadPoolExecutor` y `as_completed`.  
Resultados guardados en `resultados.json` y logs detallados en consola.

---

## Estructura del proyecto

│
├── src/
│ ├── main.py
│ ├── http_tasks.py
│ └── file_tasks.py
│
├── data/
│ └── urls.txt
├── requirements.txt
├── .gitignore
└── resultados.json


---

## Instalación

1. Clonar el repositorio:

```bash
git clone https://github.com/TU_USUARIO/bellido-brayan-clases-leccion5.git
cd bellido-brayan-clases-leccion5

Crear y activar entorno virtual:

Windows:

python -m venv venv
venv\Scripts\activate


Instalar dependencias:

pip install -r requirements.txt

Uso

Ejecutar la aplicación:

python -m src.main


La aplicación:

Carga URLs desde data/urls.txt.

Ejecuta peticiones HTTP concurrentes con timeout y reintentos.

Procesa resultados a medida que completan (as_completed).

Guarda los resultados en resultados.json.

Muestra un resumen de peticiones exitosas y fallidas en consola.

Consideraciones técnicas

ThreadPoolExecutor con max_workers = mínimo entre 10 y cantidad de URLs.

Reintentos con backoff exponencial para errores HTTP y timeouts.

Logging informativo y estructurado.

Resultados guardados como JSON


Archivos clave

src/main.py: flujo principal de la aplicación.

src/http_tasks.py: funciones para peticiones HTTP con timeout y reintentos.

src/file_tasks.py: funciones para cargar URLs desde archivo.

data/urls.txt: lista de URLs a consultar.

resultados.json: resultados finales de las peticiones.


.gitignore recomendado
venv/
__pycache__/
*.pyc
*.log
data/
resultados.json


