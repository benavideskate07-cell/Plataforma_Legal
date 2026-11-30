# =====================================================

# config.py
# -----------------------------------------------------
# Modulo de configuracion global del sistema

# Este archivo centraliza las rutas utilizadas por la aplicacion,
# permitiendo que cualquier modulo pueda acceder a archivos criticos
# (como la base de datos o scripts SQL) desde una unica fuente

# Ventjas:
# - Evita rutas hardcodeadas
# - Facilita el mantenimiento del proyecto
# . Permite mover la aplicacion entre equipos sin modificar codigo
# - Mejora la organizacion y escabilidad

# Proyecto: PMV Plataforma Legal LEGALIS - SENA ADSO

# Autor: Equipo de desarrollo

# Verson: 1.0

# =============================================================

# Importemos la libreria "os" para poder interactuar con el sistema operativo.
# Permite realizar tareas comunes como leer carpetas, crear archivos, buscar rutas y ejecutar comandos del sistema
# sin importar el sistema operativo (Windows, Mac o Linux)
import os

# --- SECCION 1: RUTAS DE ARCHIVOS -------------
# Obtenemos la ruta de la carpeta donde se encuentra este archivo Python
# "_file_" representa el archivo actual y "os.path.dirname()"
# devuelve unicamente la carpeta que lo contiene
# Resultado: H:\Mi unidad\Plataforma_Lega\database
CARPETA_ACTUAL = os.path.dirname(__file__)
print(CARPETA_ACTUAL)

# Construimos la ruta completa de la base de datos
# "os.path.join()" une partes de una ruta de forma segura
# para que funcione correctamente en cualquier sistema operativo
# Resultado: H:\Mi unidad\Plataforma_Legal\database\plataforma_legal.db
RUTA_BD = os.path.join(CARPETA_ACTUAL, "plataforma_legal.db")
print(RUTA_BD)

# Creamos la ruta completa del archivo "schema.sql",
# el cual normalmente contiene las instrucciones SQL
# necesaria para crear las tablas y estructura de la base de datos
# Resultado: H:\Mi unidad\Plataforma_Legal\database\schema.sql
RUTA_SCHEMA = os.path.join(CARPETA_ACTUAL, "schema.sql")
print (RUTA_SCHEMA)

# =================================================================
# NOTA PARA EL APRENDIZ:
# Centralizar estos datos evita errores de rutas al mover el proyecto de carpeta
# =================================================================

# ── SECCIÓN 2: RUTAS DE ALMACENAMIENTO DEL CATÁLOGO (INCREMENTO 4) ──

# >>> INICIO ADENDO INCREMENTO 4 — CU-04 Gestionar catálogo

# ───────────────────────────────────────────────────────────
# Elemento:           Constante CARPETA_RAIZ
# Comentario técnico: Guarda la ruta completa de la carpeta principal del proyecto (una carpeta más arriba que database).
# Función técnica:    Poder calcular rutas del proyecto sin importar desde dónde se ejecute el programa.
# Rol arquitectónico: Dato base para las rutas de almacenamiento de archivos del catálogo.
# Diccionario:
#   - os.path.abspath(): convierte una ruta en ruta absoluta, es decir, completa desde la raíz del disco. Ejemplo: C:\Plataforma_Legal_Ag_IA\database.
#   - os.path.dirname(): devuelve la carpeta superior de una ruta (la carpeta que contiene a otra).
#   - carpeta raíz: la carpeta principal que contiene todo el proyecto (database, logic, controllers, static...).
#   - CARPETA_ACTUAL: constante de arriba con la ruta de la carpeta database.
#   - Ejemplo de resultado: C:\Plataforma_Legal_Ag_IA.
#   - CARPETA_RAIZ: constante con la ruta de la carpeta principal del proyecto.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - ruta: dirección de un archivo o de una carpeta.
#   - catálogo: conjunto de plantillas que el sistema administra y muestra.
# ───────────────────────────────────────────────────────────
CARPETA_RAIZ      = os.path.dirname(os.path.abspath(CARPETA_ACTUAL))

# ───────────────────────────────────────────────────────────
# Elemento:           Constante RUTA_WORD_PRIVADA
# Comentario técnico: Guarda la ruta de la carpeta privada donde se guardan los archivos Word (.docx) de las plantillas.
# Función técnica:    Tener un solo lugar que diga dónde se guardan los documentos Word, que en este incremento nadie descarga.
# Rol arquitectónico: Configuración del almacenamiento seguro de archivos del catálogo.
# Diccionario:
#   - os.path.join(): une partes de una ruta poniendo el separador correcto según el sistema operativo.
#   - CARPETA_RAIZ: carpeta principal del proyecto.
#   - almacen_privado: carpeta que NO está dentro de static, así que el navegador no puede abrir sus archivos escribiendo una dirección.
#   - plantillas_word: subcarpeta donde quedan los archivos Word.
#   - Ejemplo de resultado: C:\Plataforma_Legal_Ag_IA\almacen_privado\plantillas_word.
#   - RUTA_WORD_PRIVADA: constante con la ruta de la carpeta privada de los archivos Word.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - ruta: dirección de un archivo o de una carpeta.
#   - catálogo: conjunto de plantillas que el sistema administra y muestra.
#   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
#   - navegador: programa para ver páginas web, como Chrome o Edge.
#   - incremento: entrega parcial del proyecto que agrega una parte que funciona.
# ───────────────────────────────────────────────────────────
RUTA_WORD_PRIVADA = os.path.join(CARPETA_RAIZ,'almacen_privado','plantillas_word')

# ───────────────────────────────────────────────────────────
# Elemento:           Constante RUTA_PORTADAS
# Comentario técnico: Guarda la ruta de la carpeta pública donde se guardan las imágenes de portada de las plantillas.
# Función técnica:    Indicar dónde están las imágenes que el navegador puede pedir directamente para mostrarlas.
# Rol arquitectónico: Configuración de las imágenes (recursos estáticos) que ve el cliente.
# Diccionario:
#   - os.path.join(): une partes de una ruta poniendo el separador correcto según el sistema operativo.
#   - CARPETA_RAIZ: carpeta principal del proyecto.
#   - static: carpeta estándar de Flask para archivos que el navegador puede pedir directamente (imágenes, CSS, JavaScript).
#   - plantillas: subcarpeta donde se guardan las portadas (carátulas) de las plantillas.
#   - recurso estático: archivo que se entrega tal cual, sin procesarlo, como una imagen.
#   - Ejemplo de resultado: C:\Plataforma_Legal_Ag_IA\static\plantillas.
#   - RUTA_PORTADAS: constante con la ruta de la carpeta pública de las portadas.
#   - = (un signo igual): guarda el valor de la derecha en el nombre de la izquierda; no compara.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - ruta: dirección de un archivo o de una carpeta.
#   - navegador: programa para ver páginas web, como Chrome o Edge.
#   - Flask: herramienta de Python para construir páginas y aplicaciones web.
#   - CSS: lenguaje que define la apariencia de una página web.
#   - JavaScript: lenguaje que da comportamiento a una página web.
# ───────────────────────────────────────────────────────────
RUTA_PORTADAS     = os.path.join(CARPETA_RAIZ,'static','plantillas')

# ───────────────────────────────────────────────────────────
# Elemento:           Instrucción os.makedirs(RUTA_WORD_PRIVADA, exist_ok=True)
# Comentario técnico: Crea la carpeta privada de los archivos Word si todavía no existe.
# Función técnica:    Evitar un error al guardar el primer archivo Word por falta de carpeta.
# Rol arquitectónico: Preparación del almacenamiento al cargar la configuración.
# Diccionario:
#   - os.makedirs(): crea una carpeta y, si hace falta, también las carpetas intermedias que no existan.
#   - exist_ok=True: si la carpeta ya existe, no se produce ningún error.
#   - Observación: esta línea solo crea la carpeta del Word. La carpeta de portadas (RUTA_PORTADAS) no se crea aquí; la crea controllers/catalogo.py (con os.makedirs) cuando guarda la primera portada. Mientras no exista, el listado muestra "Sin portada".
#   - RUTA_WORD_PRIVADA: constante con la ruta de la carpeta privada de los archivos Word.
#   - constante: dato escrito en MAYÚSCULAS que no debe cambiar mientras el programa corre.
#   - ruta: dirección de un archivo o de una carpeta.
# ───────────────────────────────────────────────────────────
os.makedirs(RUTA_WORD_PRIVADA, exist_ok=True)

# <<< FIN ADENDO INCREMENTO 4


# ══════════════════════════════════════════════════════
# NOTA PARA EL APRENDIZ:
# Centralizar estos datos evita errores de rutas al mover el proyecto de carpeta.
# Cuando se requiera la ruta de la base de datos, del schema.sql, de las portadas o de los
# archivos Word, se debe importar desde este archivo en lugar de escribirla de nuevo.
# Ejemplo: from database.config import RUTA_BD
# ══════════════════════════════════════════════════════