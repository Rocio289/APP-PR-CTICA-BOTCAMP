## Aplicación web Flask con Sqlite
- Programa hecho en python con el framework flask y sqlite

## Estructura del proyecto
```
main.py → Punto de entrada de la aplicación.
registros_peliculas/ → Carpeta principal de la app
├── routes.py → Define las rutas y vistas
├── models.py → Funciones para acceder a la base de datos
├── forms.py → Formularios con Flask-WTF
├── conexion.py → Clase de conexión a SQLite
├── templates/ → Plantillas HTML
└── static/ → Archivos estáticos (CSS, Pico.css)
data/peliculas.sqlite → Base de datos SQLite
config.py → Configuración de Flask
.env → Variables de entorno

```

## Requisitos previos
Debes tener instalado en tu sistema:  
- Python 3.10+  
- pip  
- virtualenv (opcional, pero recomendado)  

## Instalación y configuración
Clonar el repositorio:  
```bash
- git clone https://github.com/TU_USUARIO/TU_REPO.git
cd registro_peliculas

- Crear un entorno virtual:
python -m venv entorno

- Activar el entorno virtual:
En Windows (PowerShell):
.\entorno\Scripts\Activate.ps1
En Linux/Mac:
source entorno/bin/activate

- Instalar dependencias:
pip install -r requirements.txt

- Configurar variables de entorno en un archivo .env:
FLASK_APP=main.py
FLASK_DEBUG=True
OMDB_API_KEY=<tu_api_key_de_omdb>

```
## Ejecución de la aplicación
- Instalar dotenv

    pip install python-dotenv

- crear el archivo .env y dentro agregar los siguientes parametros:

    FLASK_APP=main.py  
    FLASK_DEBUG=True  
- Ejecutar desde la terminal el comando:  
    flask run
- La aplicación estará disponible en:
    http://127.0.0.1:5000



## Funcionalidad
- Página principal para buscar películas por título y año.

- Muestra resultados con poster, título y año.

- Página de detalle con director, género, sinopsis y comentarios de usuarios.

- Permite agregar comentarios, con validación de nombre y mensaje.

## Autoría

Proyecto desarrollado por Rocío Martínez  
Curso: KeepCoding > Práctica final bootcamp