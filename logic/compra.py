# ═══════════════════════════════════════════════════════════
# ARCHIVO:    compra.py
# FUNCIÓN:    Modelo de Compra para el incremento CU-07 (Comprar documento)
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# VERSIÓN:    1.0 (Incremento CU-07, comentado en lenguaje sencillo para aprendizaje)
# ═══════════════════════════════════════════════════════════

# ───────────────────────────────────────────────────────────
# Elemento:           import sqlite3
# Comentario técnico: Importa el módulo estándar de Python para interactuar con bases de datos SQLite y capturar sus excepciones.
# Función técnica:    Permite manejar errores específicos de integridad y de base de datos (IntegrityError y Error) durante las consultas y transacciones.
# Rol arquitectónico: Dependencia de persistencia en la capa Modelo (MVC) de LEGALIS.
# Diccionario:
#   - import: instrucción de Python que incorpora un módulo para usar sus herramientas en este archivo.
#   - sqlite3: librería integrada en Python para trabajar con bases de datos SQLite.
#   - base de datos: sistema organizado en tablas donde se almacena la información de la plataforma.
#   - capa Modelo: parte de la arquitectura MVC encargada de los datos y las reglas del negocio.
# ───────────────────────────────────────────────────────────
import sqlite3


# ── CONSTANTES DE MÓDULO ────────────────────────────────────

# ───────────────────────────────────────────────────────────
# Elemento:           Constante ERROR_BD
# Comentario técnico: Define el código de control que identifica un fallo técnico ocurrido al operar con la base de datos.
# Función técnica:    Estandariza la respuesta de error técnico para que el Controlador la reconozca sin depender de mensajes internos de SQLite.
# Rol arquitectónico: Constante de comunicación entre la capa Modelo y la capa Controlador.
# Diccionario:
#   - constante: nombre escrito en mayúsculas que guarda un valor fijo durante la ejecución del programa.
#   - ERROR_BD: código que indica una falla técnica en la base de datos.
#   - Controlador: capa del patrón MVC que recibe las peticiones y coordina las respuestas.
# ───────────────────────────────────────────────────────────
ERROR_BD = "ERROR_BD"

# ───────────────────────────────────────────────────────────
# Elemento:           Constante DUPLICADA
# Comentario técnico: Define el código de control que indica que el usuario ya compró previamente la misma plantilla.
# Función técnica:    Comunica la violación de la regla de no duplicidad sobre el par (usuario_id, plantilla_id).
# Rol arquitectónico: Código de control de regla de negocio en la capa Modelo (CU-07).
# Diccionario:
#   - DUPLICADA: código que señala que ya existe una compra previa del mismo usuario para esa plantilla.
#   - unicidad compuesta: regla que impide repetir la combinación de dos columnas juntas.
# ───────────────────────────────────────────────────────────
DUPLICADA = "DUPLICADA"

# ───────────────────────────────────────────────────────────
# Elemento:           Constante NO_EXISTE
# Comentario técnico: Define el código de control que indica que el registro consultado no se encontró en la base de datos.
# Función técnica:    Informa cuando no existe la plantilla solicitada o no existe la compra consultada para descarga.
# Rol arquitectónico: Código de control estándar compartido con el patrón de la capa Modelo en LEGALIS.
# Diccionario:
#   - NO_EXISTE: código que avisa que el registro buscado no está guardado en la tabla.
#   - registro: fila individual de datos almacenada dentro de una tabla.
# ───────────────────────────────────────────────────────────
NO_EXISTE = "NO_EXISTE"


# ───────────────────────────────────────────────────────────
# Elemento:           class Compra:
# Comentario técnico: Declara la clase Compra que representa la entidad transaccional de adquisición de plantillas legales.
# Función técnica:    Agrupa los atributos de una compra y los métodos de consulta y registro en SQLite mediante SQL parametrizado.
# Rol arquitectónico: Entidad principal de la capa Modelo (MVC) para el caso de uso CU-07 (Comprar documento).
# Diccionario:
#   - class: palabra reservada de Python que define un molde (clase) con atributos y métodos.
#   - Compra: clase que representa una compra registrada en la tabla compras.
#   - CU-07: caso de uso correspondiente a la compra de un documento legal.
# ───────────────────────────────────────────────────────────
class Compra:

    # ───────────────────────────────────────────────────────────
    # Elemento:           Atributo de clase ERROR_BD
    # Comentario técnico: Expone la constante ERROR_BD directamente como atributo de la clase Compra.
    # Función técnica:    Permite que el Controlador compare resultados usando Compra.ERROR_BD sin importar constantes sueltas.
    # Rol arquitectónico: Interfaz de constantes de control del Modelo hacia el Controlador.
    # Diccionario:
    #   - atributo de clase: dato fijo accesible directamente desde el nombre de la clase.
    #   - Compra.ERROR_BD: forma de leer el código de error de base de datos desde la clase Compra.
    # ───────────────────────────────────────────────────────────
    ERROR_BD = ERROR_BD

    # ───────────────────────────────────────────────────────────
    # Elemento:           Atributo de clase DUPLICADA
    # Comentario técnico: Expone la constante DUPLICADA directamente como atributo de la clase Compra.
    # Función técnica:    Permite identificar compras repetidas mediante Compra.DUPLICADA en otras capas.
    # Rol arquitectónico: Interfaz de constantes de control del Modelo hacia el Controlador.
    # Diccionario:
    #   - Compra.DUPLICADA: código de clase que representa una compra duplicada del mismo usuario y plantilla.
    # ───────────────────────────────────────────────────────────
    DUPLICADA = DUPLICADA

    # ───────────────────────────────────────────────────────────
    # Elemento:           Atributo de clase NO_EXISTE
    # Comentario técnico: Expone la constante NO_EXISTE directamente como atributo de la clase Compra.
    # Función técnica:    Permite identificar registros inexistentes mediante Compra.NO_EXISTE en otras capas.
    # Rol arquitectónico: Interfaz de constantes de control del Modelo hacia el Controlador.
    # Diccionario:
    #   - Compra.NO_EXISTE: código de clase que indica ausencia del registro solicitado.
    # ───────────────────────────────────────────────────────────
    NO_EXISTE = NO_EXISTE

    # ───────────────────────────────────────────────────────────
    # Elemento:           def __init__(self):
    # Comentario técnico: Define el método constructor que inicializa los atributos de una instancia de Compra.
    # Función técnica:    Crea los cinco atributos aprobados en el diagrama de clases de CU-07 con valor inicial None.
    # Rol arquitectónico: Inicializador de objetos de la entidad Compra en la capa Modelo.
    # Diccionario:
    #   - __init__: método especial de Python que se ejecuta automáticamente al crear un objeto de la clase.
    #   - self: referencia al objeto actual que se está construyendo.
    # ───────────────────────────────────────────────────────────
    def __init__(self):
        # ───────────────────────────────────────────────────────────
        # Elemento:           self.id = None
        # Comentario técnico: Inicializa el atributo identificador único de la compra sin valor asignado.
        # Función técnica:    Reserva el espacio para almacenar el entero autoincremental generado por SQLite.
        # Rol arquitectónico: Representa la clave primaria de la tabla compras en el objeto Modelo.
        # Diccionario:
        #   - id: número entero único que identifica cada fila de la tabla compras.
        #   - None: valor especial de Python que representa ausencia de dato.
        # ───────────────────────────────────────────────────────────
        self.id = None

        # ───────────────────────────────────────────────────────────
        # Elemento:           self.usuario_id = None
        # Comentario técnico: Inicializa el atributo que guarda el identificador del usuario comprador.
        # Función técnica:    Almacena la referencia al usuario propietario de la compra.
        # Rol arquitectónico: Representa la clave foránea hacia usuarios(id) dentro del Modelo Compra.
        # Diccionario:
        #   - usuario_id: identificador numérico del usuario que realiza la compra.
        #   - clave foránea: campo que enlaza una tabla con la clave primaria de otra tabla.
        # ───────────────────────────────────────────────────────────
        self.usuario_id = None

        # ───────────────────────────────────────────────────────────
        # Elemento:           self.plantilla_id = None
        # Comentario técnico: Inicializa el atributo que guarda el identificador de la plantilla adquirida.
        # Función técnica:    Almacena la referencia a la plantilla legal objeto de la transacción.
        # Rol arquitectónico: Representa la clave foránea hacia plantillas(id) dentro del Modelo Compra.
        # Diccionario:
        #   - plantilla_id: identificador numérico de la plantilla comprada.
        # ───────────────────────────────────────────────────────────
        self.plantilla_id = None

        # ───────────────────────────────────────────────────────────
        # Elemento:           self.precio_pagado = None
        # Comentario técnico: Inicializa el atributo que almacena el valor pagado en la compra.
        # Función técnica:    Reserva el atributo de tipo real para registrar el monto exacto de la transacción.
        # Rol arquitectónico: Dato financiero histórico de la entidad Compra en la capa Modelo.
        # Diccionario:
        #   - precio_pagado: valor monetario pagado por la plantilla en el momento de la compra.
        #   - real: tipo de dato numérico con decimales en SQLite (REAL).
        # ───────────────────────────────────────────────────────────
        self.precio_pagado = None

        # ───────────────────────────────────────────────────────────
        # Elemento:           self.fecha_compra = None
        # Comentario técnico: Inicializa el atributo que almacena la fecha y hora de la compra.
        # Función técnica:    Reserva el atributo de texto correspondiente a la marca temporal asignada por SQLite.
        # Rol arquitectónico: Dato de trazabilidad temporal de la entidad Compra en la capa Modelo.
        # Diccionario:
        #   - fecha_compra: fecha y hora en que se registró la compra en la base de datos.
        # ───────────────────────────────────────────────────────────
        self.fecha_compra = None

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod
    # Comentario técnico: Decorador que vincula el siguiente método directamente a la clase Compra.
    # Función técnica:    Permite invocar ya_fue_comprada desde Compra o desde una instancia sin requerir atributos previos.
    # Rol arquitectónico: Facilita la consulta directa de reglas de negocio desde el Controlador en la capa Modelo.
    # Diccionario:
    #   - @classmethod: marca que convierte una función de clase en método de clase, recibiendo cls como primer argumento.
    # ───────────────────────────────────────────────────────────
    @classmethod
    # ───────────────────────────────────────────────────────────
    # Elemento:           def ya_fue_comprada(cls, usuario_id, plantilla_id):
    # Comentario técnico: Define el método que verifica si un usuario ya adquirió una plantilla específica.
    # Función técnica:    Recibe usuario_id y plantilla_id para consultar en compras mediante SQL parametrizado.
    # Rol arquitectónico: Servicio de verificación de unicidad de compra en la capa Modelo (CU-07).
    # Diccionario:
    #   - cls: parámetro que representa a la propia clase Compra dentro de un método de clase.
    #   - ya_fue_comprada: método que comprueba la existencia previa de la combinación usuario_id y plantilla_id.
    # ───────────────────────────────────────────────────────────
    def ya_fue_comprada(cls, usuario_id, plantilla_id):
        # ───────────────────────────────────────────────────────────
        # Elemento:           from database.conexion import obtener_conexion
        # Comentario técnico: Importa localmente la función encargada de abrir la conexión con SQLite.
        # Función técnica:    Evita dependencias circulares entre módulos al cargar el proyecto.
        # Rol arquitectónico: Enlace entre la capa Modelo y el módulo central de conexión a datos.
        # Diccionario:
        #   - importación local: importación ubicada dentro de un método en vez de al inicio del archivo.
        #   - obtener_conexion: función del proyecto que abre la base de datos con claves foráneas activadas.
        # ───────────────────────────────────────────────────────────
        from database.conexion import obtener_conexion

        # ───────────────────────────────────────────────────────────
        # Elemento:           conexion = None
        # Comentario técnico: Inicializa la variable de conexión en None antes del bloque vigilado.
        # Función técnica:    Garantiza que el bloque finally pueda comprobar si la conexión llegó a abrirse antes de cerrarla.
        # Rol arquitectónico: Control seguro de recursos de base de datos en la capa Modelo.
        # Diccionario:
        #   - conexion: variable que contendrá el canal activo hacia la base de datos SQLite.
        # ───────────────────────────────────────────────────────────
        conexion = None

        # ───────────────────────────────────────────────────────────
        # Elemento:           try:
        # Comentario técnico: Inicia el bloque protegido para ejecutar la consulta de verificación en SQLite.
        # Función técnica:    Permite interceptar cualquier error de base de datos sin detener abruptamente la aplicación.
        # Rol arquitectónico: Manejo controlado de excepciones técnicas en la capa Modelo.
        # Diccionario:
        #   - try: bloque de Python que vigila instrucciones propensas a lanzar errores.
        # ───────────────────────────────────────────────────────────
        try:
            # ───────────────────────────────────────────────────────────
            # Elemento:           conexion = obtener_conexion()
            # Comentario técnico: Abre una conexión activa hacia la base de datos usando la función del proyecto.
            # Función técnica:    Obtiene el canal configurado con PRAGMA foreign_keys = ON y row_factory = sqlite3.Row.
            # Rol arquitectónico: Acceso estandarizado a SQLite desde la capa Modelo.
            # Diccionario:
            #   - PRAGMA foreign_keys = ON: configuración de SQLite que exige respetar las claves foráneas.
            # ───────────────────────────────────────────────────────────
            conexion = obtener_conexion()

            # ───────────────────────────────────────────────────────────
            # Elemento:           cursor = conexion.cursor()
            # Comentario técnico: Crea el objeto cursor a partir de la conexión abierta.
            # Función técnica:    Proporciona la interfaz necesaria para enviar sentencias SQL y leer filas resultantes.
            # Rol arquitectónico: Herramienta de ejecución de consultas en la capa Modelo.
            # Diccionario:
            #   - cursor: objeto que envía órdenes SQL a la base de datos y recupera sus resultados.
            # ───────────────────────────────────────────────────────────
            cursor = conexion.cursor()

            # ───────────────────────────────────────────────────────────
            # Elemento:           sql = "SELECT id FROM compras WHERE usuario_id = ? AND plantilla_id = ?"
            # Comentario técnico: Define la consulta SQL parametrizada para buscar una compra previa por usuario y plantilla.
            # Función técnica:    Usa marcadores ? para validar la combinación compuesta usuario_id + plantilla_id sin concatenar textos.
            # Rol arquitectónico: Consulta segura de negocio contra inyección SQL en la capa Modelo.
            # Diccionario:
            #   - SELECT: orden SQL que lee columnas de una tabla.
            #   - marcador ?: espacio reservado que recibe un parámetro de forma segura en SQLite.
            #   - inyección SQL: ataque que intenta alterar una consulta concatenando valores externos.
            # ───────────────────────────────────────────────────────────
            sql = "SELECT id FROM compras WHERE usuario_id = ? AND plantilla_id = ?"

            # ───────────────────────────────────────────────────────────
            # Elemento:           cursor.execute(sql, (usuario_id, plantilla_id))
            # Comentario técnico: Ejecuta la consulta enviando usuario_id y plantilla_id como tupla de parámetros.
            # Función técnica:    Enlaza cada marcador ? con su valor correspondiente en orden posicional.
            # Rol arquitectónico: Ejecución segura de lectura en SQLite dentro de la capa Modelo.
            # Diccionario:
            #   - execute: método del cursor que envía la sentencia SQL y sus parámetros a la base de datos.
            #   - tupla: colección ordenada e inmutable escrita entre paréntesis.
            # ───────────────────────────────────────────────────────────
            cursor.execute(sql, (usuario_id, plantilla_id))

            # ───────────────────────────────────────────────────────────
            # Elemento:           fila = cursor.fetchone()
            # Comentario técnico: Recupera la primera coincidencia encontrada por la consulta o None si no existe compra.
            # Función técnica:    Obtiene el resultado único necesario para saber si ya hubo compra previa.
            # Rol arquitectónico: Lectura puntual del estado en base de datos desde la capa Modelo.
            # Diccionario:
            #   - fetchone: método del cursor que devuelve una fila o None cuando no hay resultados.
            #   - fila: registro encontrado por la consulta SQL.
            # ───────────────────────────────────────────────────────────
            fila = cursor.fetchone()

            # ───────────────────────────────────────────────────────────
            # Elemento:           return True, fila is not None
            # Comentario técnico: Devuelve confirmación de consulta exitosa junto con el valor booleano de existencia.
            # Función técnica:    Retorna (True, True) si la plantilla ya fue comprada por el usuario o (True, False) si no existe compra.
            # Rol arquitectónico: Respuesta estructurada de la capa Modelo hacia el Controlador.
            # Diccionario:
            #   - is not None: expresión que evalúa si fila contiene un registro válido.
            #   - booleano: tipo de dato lógico que solo admite True (verdadero) o False (falso).
            # ───────────────────────────────────────────────────────────
            return True, fila is not None

        # ───────────────────────────────────────────────────────────
        # Elemento:           except sqlite3.Error as error_bd:
        # Comentario técnico: Captura cualquier excepción técnica lanzada por SQLite durante la consulta.
        # Función técnica:    Aísla fallos de tabla, conexión o motor SQLite y guarda el detalle en la variable error_bd.
        # Rol arquitectónico: Protección ante fallos de persistencia en la capa Modelo.
        # Diccionario:
        #   - except: bloque que se ejecuta únicamente cuando ocurre el error indicado dentro del try.
        #   - sqlite3.Error: clase base de errores técnicos generados por SQLite.
        # ───────────────────────────────────────────────────────────
        except sqlite3.Error as error_bd:
            # ───────────────────────────────────────────────────────────
            # Elemento:           print(f"# Error al verificar compra previa: {error_bd}")
            # Comentario técnico: Registra en la consola técnica el detalle del error ocurrido al consultar compras.
            # Función técnica:    Facilita el diagnóstico técnico sin exponer errores internos al usuario final.
            # Rol arquitectónico: Trazabilidad técnica de errores en la capa Modelo.
            # Diccionario:
            #   - print: función que muestra texto informativo en la consola de ejecución.
            #   - f-string: cadena formateada con f que inserta valores de variables entre llaves.
            # ───────────────────────────────────────────────────────────
            print(f"# Error al verificar compra previa: {error_bd}")

            # ───────────────────────────────────────────────────────────
            # Elemento:           return False, cls.ERROR_BD
            # Comentario técnico: Informa al llamador que la consulta falló por un error de base de datos.
            # Función técnica:    Devuelve False acompañado del código de control ERROR_BD.
            # Rol arquitectónico: Traducción de excepción técnica a código de control en la capa Modelo.
            # Diccionario:
            #   - cls.ERROR_BD: constante de la clase Compra que identifica un error de base de datos.
            # ───────────────────────────────────────────────────────────
            return False, cls.ERROR_BD

        # ───────────────────────────────────────────────────────────
        # Elemento:           finally:
        # Comentario técnico: Define el bloque de limpieza que se ejecuta siempre al finalizar el método.
        # Función técnica:    Asegura la liberación del canal con SQLite independientemente de si hubo éxito o error.
        # Rol arquitectónico: Cierre garantizado de recursos en la capa Modelo.
        # Diccionario:
        #   - finally: bloque obligatorio que corre siempre al terminar try/except.
        # ───────────────────────────────────────────────────────────
        finally:
            # ───────────────────────────────────────────────────────────
            # Elemento:           if conexion:
            # Comentario técnico: Comprueba si la conexión llegó a crearse antes de intentar cerrarla.
            # Función técnica:    Evita un error AttributeError si falló la apertura inicial de la conexión.
            # Rol arquitectónico: Validación defensiva de cierre de recursos en la capa Modelo.
            # Diccionario:
            #   - if conexion: evalúa como verdadero cuando conexion contiene una conexión abierta y no None.
            # ───────────────────────────────────────────────────────────
            if conexion:
                # ───────────────────────────────────────────────────────────
                # Elemento:           conexion.close()
                # Comentario técnico: Cierra la conexión abierta con la base de datos SQLite.
                # Función técnica:    Libera el manejador de archivo y los recursos asociados a la consulta.
                # Rol arquitectónico: Finalización limpia del acceso a datos en la capa Modelo.
                # Diccionario:
                #   - close(): método que cierra el canal de comunicación con SQLite.
                # ───────────────────────────────────────────────────────────
                conexion.close()

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod
    # Comentario técnico: Decorador que asocia el método registrar directamente con la clase Compra.
    # Función técnica:    Permite ejecutar Compra.registrar(...) o instancia.registrar(...) con los parámetros aprobados.
    # Rol arquitectónico: Punto de entrada transaccional de registro de compra en la capa Modelo (CU-07).
    # Diccionario:
    #   - @classmethod: decorador que pasa la clase cls como primer argumento al método.
    # ───────────────────────────────────────────────────────────
    @classmethod
    # ───────────────────────────────────────────────────────────
    # Elemento:           def registrar(cls, usuario_id, plantilla_id, precio_pagado):
    # Comentario técnico: Define el método que ejecuta el flujo aprobado para registrar una compra en SQLite.
    # Función técnica:    Valida existencia y estado ACTIVO de la plantilla, descarta duplicados e inserta en compras con transacción.
    # Rol arquitectónico: Operación principal de persistencia transaccional del Modelo Compra (CU-07).
    # Diccionario:
    #   - usuario_id: identificador del usuario que realiza la compra.
    #   - plantilla_id: identificador de la plantilla adquirida.
    #   - precio_pagado: precio pagado recibido desde el Controlador sin alteración.
    # ───────────────────────────────────────────────────────────
    def registrar(cls, usuario_id, plantilla_id, precio_pagado):
        # ───────────────────────────────────────────────────────────
        # Elemento:           from database.conexion import obtener_conexion
        # Comentario técnico: Importa localmente la función encargada de abrir la conexión con SQLite.
        # Función técnica:    Previene importaciones circulares entre la capa Modelo y la capa de datos.
        # Rol arquitectónico: Enlace entre la capa Modelo y el módulo central de conexión.
        # Diccionario:
        #   - obtener_conexion: función que devuelve una conexión SQLite configurada para el proyecto.
        # ───────────────────────────────────────────────────────────
        from database.conexion import obtener_conexion

        # ───────────────────────────────────────────────────────────
        # Elemento:           conexion = None
        # Comentario técnico: Inicializa la variable conexion en None antes de abrir la transacción.
        # Función técnica:    Permite comprobar en except y finally si hay una conexión activa para revertir o cerrar.
        # Rol arquitectónico: Preparación segura de manejo transaccional en la capa Modelo.
        # Diccionario:
        #   - transacción: conjunto de operaciones de base de datos que se confirman juntas o se revierten por completo.
        # ───────────────────────────────────────────────────────────
        conexion = None

        # ───────────────────────────────────────────────────────────
        # Elemento:           try:
        # Comentario técnico: Abre el bloque protegido que agrupa las consultas de validación y la inserción de la compra.
        # Función técnica:    Garantiza que cualquier fallo técnico o de integridad dispare ROLLBACK en los bloques except.
        # Rol arquitectónico: Control transaccional de la operación de compra en la capa Modelo.
        # Diccionario:
        #   - ROLLBACK: operación que deshace los cambios pendientes cuando ocurre un error en una transacción.
        # ───────────────────────────────────────────────────────────
        try:
            # ───────────────────────────────────────────────────────────
            # Elemento:           conexion = obtener_conexion()
            # Comentario técnico: Abre la conexión con la base de datos SQLite para ejecutar el flujo de registro.
            # Función técnica:    Activa las claves foráneas y habilita el acceso a columnas por nombre.
            # Rol arquitectónico: Inicio del canal de persistencia en la capa Modelo.
            # Diccionario:
            #   - sqlite3.Row: formato de fila que permite acceder a cada columna por su nombre.
            # ───────────────────────────────────────────────────────────
            conexion = obtener_conexion()

            # ───────────────────────────────────────────────────────────
            # Elemento:           cursor = conexion.cursor()
            # Comentario técnico: Crea el cursor para enviar las consultas y la inserción dentro de la misma conexión.
            # Función técnica:    Permite consultar plantillas, validar compras previas e insertar el nuevo registro.
            # Rol arquitectónico: Ejecutor de sentencias SQL de la operación de compra.
            # Diccionario:
            #   - cursor: objeto encargado de ejecutar sentencias SQL sobre la conexión activa.
            # ───────────────────────────────────────────────────────────
            cursor = conexion.cursor()

            # ───────────────────────────────────────────────────────────
            # Elemento:           sql_plantilla = "SELECT id, estado FROM plantillas WHERE id = ?"
            # Comentario técnico: Define la consulta parametrizada para comprobar si la plantilla existe y leer su estado.
            # Función técnica:    Busca la fila en plantillas por plantilla_id utilizando un marcador ? seguro.
            # Rol arquitectónico: Paso 1 del diagrama de actividades de registrar() en la capa Modelo.
            # Diccionario:
            #   - plantillas: tabla del catálogo donde se almacenan las plantillas y su estado.
            #   - estado: columna que indica si la plantilla está en condición ACTIVO o INACTIVO.
            # ───────────────────────────────────────────────────────────
            sql_plantilla = "SELECT id, estado FROM plantillas WHERE id = ?"

            # ───────────────────────────────────────────────────────────
            # Elemento:           cursor.execute(sql_plantilla, (plantilla_id,))
            # Comentario técnico: Ejecuta la consulta parametrizada enviando plantilla_id como tupla de un elemento.
            # Función técnica:    Reemplaza el marcador ? de forma segura para buscar la plantilla indicada.
            # Rol arquitectónico: Validación previa de existencia de la plantilla en la capa Modelo.
            # Diccionario:
            #   - (plantilla_id,): tupla de un solo valor; la coma final es obligatoria en Python.
            # ───────────────────────────────────────────────────────────
            cursor.execute(sql_plantilla, (plantilla_id,))

            # ───────────────────────────────────────────────────────────
            # Elemento:           fila_plantilla = cursor.fetchone()
            # Comentario técnico: Obtiene la fila de la plantilla encontrada o None si el identificador no existe.
            # Función técnica:    Entrega el registro necesario para decidir si la plantilla existe y si está activa.
            # Rol arquitectónico: Lectura de verificación de existencia en la capa Modelo.
            # Diccionario:
            #   - fila_plantilla: variable que almacena el registro de la plantilla consultada o None.
            # ───────────────────────────────────────────────────────────
            fila_plantilla = cursor.fetchone()

            # ───────────────────────────────────────────────────────────
            # Elemento:           if fila_plantilla is None:
            # Comentario técnico: Evalúa si la consulta no encontró ninguna plantilla con ese plantilla_id.
            # Función técnica:    Detiene el flujo de registro antes de consultar compras o insertar registros.
            # Rol arquitectónico: Decisión "¿Existe la plantilla?" del diagrama de actividades (CU-07).
            # Diccionario:
            #   - is None: comprueba si el resultado es nulo (sin registro en la tabla).
            # ───────────────────────────────────────────────────────────
            if fila_plantilla is None:
                # ───────────────────────────────────────────────────────────
                # Elemento:           return False, cls.NO_EXISTE
                # Comentario técnico: Finaliza el método devolviendo False junto con el código NO_EXISTE.
                # Función técnica:    Informa al Controlador que la plantilla solicitada no existe en la base de datos.
                # Rol arquitectónico: Salida controlada por inexistencia de plantilla en la capa Modelo.
                # Diccionario:
                #   - cls.NO_EXISTE: código que indica que la plantilla buscada no existe.
                # ───────────────────────────────────────────────────────────
                return False, cls.NO_EXISTE

            # ───────────────────────────────────────────────────────────
            # Elemento:           if fila_plantilla["estado"] != "ACTIVO":
            # Comentario técnico: Comprueba si el estado actual de la plantilla es distinto de ACTIVO.
            # Función técnica:    Impide comprar plantillas inactivas sin inventar códigos de retorno no definidos.
            # Rol arquitectónico: Decisión "¿La plantilla está ACTIVA?" del diagrama de actividades (CU-07).
            # Diccionario:
            #   - ACTIVO: estado que indica que la plantilla está habilitada y disponible para compra.
            #   - !=: operador de comparación que significa "diferente de".
            # ───────────────────────────────────────────────────────────
            if fila_plantilla["estado"] != "ACTIVO":
                # ───────────────────────────────────────────────────────────
                # Elemento:           return False, None
                # Comentario técnico: Rechaza el registro devolviendo False sin un código de retorno adicional inventado.
                # Función técnica:    Indica que el registro fue rechazado porque la plantilla no está activa.
                # Rol arquitectónico: Salida de rechazo por regla de negocio de estado en la capa Modelo.
                # Diccionario:
                #   - rechazo controlado: finalización negativa (False) que evita guardar datos inválidos sin inventar códigos.
                # ───────────────────────────────────────────────────────────
                return False, None

            # ───────────────────────────────────────────────────────────
            # Elemento:           sql_duplicada = "SELECT id FROM compras WHERE usuario_id = ? AND plantilla_id = ?"
            # Comentario técnico: Define la consulta SQL parametrizada para comprobar si el usuario ya compró esa plantilla.
            # Función técnica:    Valida la combinación compuesta usuario_id + plantilla_id en la tabla compras.
            # Rol arquitectónico: Paso 3 del diagrama de actividades de registrar() en la capa Modelo.
            # Diccionario:
            #   - compras: tabla que almacena todas las compras realizadas en el sistema.
            #   - AND: operador lógico SQL que exige que se cumplan ambas condiciones a la vez.
            # ───────────────────────────────────────────────────────────
            sql_duplicada = "SELECT id FROM compras WHERE usuario_id = ? AND plantilla_id = ?"

            # ───────────────────────────────────────────────────────────
            # Elemento:           cursor.execute(sql_duplicada, (usuario_id, plantilla_id))
            # Comentario técnico: Ejecuta la verificación de compra previa enviando ambos identificadores como parámetros.
            # Función técnica:    Consulta la existencia de la combinación usuario_id + plantilla_id de forma segura.
            # Rol arquitectónico: Control preventivo de duplicidad antes de la inserción en la capa Modelo.
            # Diccionario:
            #   - (usuario_id, plantilla_id): tupla con los dos identificadores que reemplazan los marcadores ?.
            # ───────────────────────────────────────────────────────────
            cursor.execute(sql_duplicada, (usuario_id, plantilla_id))

            # ───────────────────────────────────────────────────────────
            # Elemento:           fila_compra = cursor.fetchone()
            # Comentario técnico: Recupera la primera fila coincidente si el usuario ya había comprado esa plantilla.
            # Función técnica:    Determina si existe un registro previo en la tabla compras para esa combinación.
            # Rol arquitectónico: Lectura del control de unicidad de compra en la capa Modelo.
            # Diccionario:
            #   - fila_compra: variable que guarda la fila encontrada o None si no existe compra previa.
            # ───────────────────────────────────────────────────────────
            fila_compra = cursor.fetchone()

            # ───────────────────────────────────────────────────────────
            # Elemento:           if fila_compra is not None:
            # Comentario técnico: Verifica si se encontró una compra previa para el mismo usuario y la misma plantilla.
            # Función técnica:    Evita intentar una inserción duplicada cuando la compra ya existe.
            # Rol arquitectónico: Decisión "¿El usuario ya compró esa plantilla?" del diagrama de actividades (CU-07).
            # Diccionario:
            #   - compra previa: registro preexistente en la tabla compras para el mismo usuario y plantilla.
            # ───────────────────────────────────────────────────────────
            if fila_compra is not None:
                # ───────────────────────────────────────────────────────────
                # Elemento:           return False, cls.DUPLICADA
                # Comentario técnico: Finaliza la operación devolviendo False y el código DUPLICADA.
                # Función técnica:    Comunica al Controlador que la compra ya fue registrada anteriormente.
                # Rol arquitectónico: Salida por regla de no duplicidad en la capa Modelo.
                # Diccionario:
                #   - cls.DUPLICADA: código de control que notifica una compra repetida.
                # ───────────────────────────────────────────────────────────
                return False, cls.DUPLICADA

            # ───────────────────────────────────────────────────────────
            # Elemento:           sql_insertar = "INSERT INTO compras (usuario_id, plantilla_id, precio_pagado) VALUES (?, ?, ?)"
            # Comentario técnico: Define la sentencia SQL parametrizada para insertar la nueva compra en la tabla compras.
            # Función técnica:    Inserta usuario_id, plantilla_id y precio_pagado; id y fecha_compra los asigna el esquema por defecto.
            # Rol arquitectónico: Escritura principal de persistencia de CU-07 en la capa Modelo.
            # Diccionario:
            #   - INSERT INTO ... VALUES: sentencia SQL que agrega una nueva fila en una tabla.
            #   - AUTOINCREMENT: mecanismo de SQLite que asigna el id consecutivo automáticamente.
            #   - DEFAULT: valor automático de fecha_compra definido en schema.sql.
            # ───────────────────────────────────────────────────────────
            sql_insertar = "INSERT INTO compras (usuario_id, plantilla_id, precio_pagado) VALUES (?, ?, ?)"

            # ───────────────────────────────────────────────────────────
            # Elemento:           cursor.execute(sql_insertar, (usuario_id, plantilla_id, precio_pagado))
            # Comentario técnico: Ejecuta la inserción enviando los tres valores recibidos sin modificar el precio.
            # Función técnica:    Registra la nueva fila dentro de la transacción activa mediante parámetros ?.
            # Rol arquitectónico: Persistencia segura del registro de compra en la capa Modelo.
            # Diccionario:
            #   - precio_pagado: monto recibido del Controlador que se guarda tal cual en la tabla compras.
            # ───────────────────────────────────────────────────────────
            cursor.execute(sql_insertar, (usuario_id, plantilla_id, precio_pagado))

            # ───────────────────────────────────────────────────────────
            # Elemento:           conexion.commit()
            # Comentario técnico: Confirma de manera permanente la transacción de inserción en SQLite.
            # Función técnica:    Hace definitivos los cambios realizados por la sentencia INSERT en el archivo de base de datos.
            # Rol arquitectónico: Cierre exitoso de la transacción en la capa Modelo (CU-07).
            # Diccionario:
            #   - COMMIT: confirmación que vuelve permanentes los cambios pendientes de una transacción.
            # ───────────────────────────────────────────────────────────
            conexion.commit()

            # ───────────────────────────────────────────────────────────
            # Elemento:           return True, None
            # Comentario técnico: Devuelve la confirmación booleana de éxito sin código de error.
            # Función técnica:    Informa al Controlador que la compra quedó registrada correctamente tras el COMMIT.
            # Rol arquitectónico: Respuesta estándar de éxito del Modelo siguiendo la convención de plantilla.py.
            # Diccionario:
            #   - True: valor lógico que indica que la operación culminó sin errores.
            #   - None: indica ausencia de error en el segundo elemento de la tupla.
            # ───────────────────────────────────────────────────────────
            return True, None

        # ───────────────────────────────────────────────────────────
        # Elemento:           except sqlite3.IntegrityError as error_bd:
        # Comentario técnico: Captura errores de integridad referencial o de unicidad producidos por SQLite.
        # Función técnica:    Intercepta fallos de clave foránea o de restricción UNIQUE durante la inserción.
        # Rol arquitectónico: Manejo especializado de restricciones de datos en la capa Modelo.
        # Diccionario:
        #   - IntegrityError: error que ocurre cuando se incumple una regla estructural como UNIQUE o FOREIGN KEY.
        # ───────────────────────────────────────────────────────────
        except sqlite3.IntegrityError as error_bd:
            # ───────────────────────────────────────────────────────────
            # Elemento:           print(f"# Error de integridad al registrar compra: {error_bd}")
            # Comentario técnico: Escribe en consola el detalle técnico de la excepción de integridad.
            # Función técnica:    Deja constancia diagnóstica del motivo por el cual SQLite rechazó la escritura.
            # Rol arquitectónico: Registro técnico de errores en la capa Modelo.
            # Diccionario:
            #   - error_bd: variable que contiene el mensaje de excepción entregado por SQLite.
            # ───────────────────────────────────────────────────────────
            print(f"# Error de integridad al registrar compra: {error_bd}")

            # ───────────────────────────────────────────────────────────
            # Elemento:           if conexion:
            # Comentario técnico: Verifica que exista una conexión abierta antes de ejecutar la reversión.
            # Función técnica:    Previene fallos al intentar invocar rollback sobre una referencia None.
            # Rol arquitectónico: Validación previa a la reversión transaccional en la capa Modelo.
            # Diccionario:
            #   - if conexion: comprueba que el canal con la base de datos esté abierto.
            # ───────────────────────────────────────────────────────────
            if conexion:
                # ───────────────────────────────────────────────────────────
                # Elemento:           conexion.rollback()
                # Comentario técnico: Revierte cualquier cambio pendiente en la transacción tras el error de integridad.
                # Función técnica:    Mantiene la base de datos consistente sin registros parciales ni bloqueos.
                # Rol arquitectónico: Garantía de atomicidad transaccional en la capa Modelo.
                # Diccionario:
                #   - rollback(): método de la conexión que anula los cambios no confirmados.
                # ───────────────────────────────────────────────────────────
                conexion.rollback()

            # ───────────────────────────────────────────────────────────
            # Elemento:           if str(error_bd).startswith("UNIQUE constraint failed"):
            # Comentario técnico: Revisa si el error de integridad correspondió específicamente a la restricción UNIQUE.
            # Función técnica:    Distingue una compra duplicada concurrente de otros errores como una clave foránea inválida.
            # Rol arquitectónico: Clasificación precisa de errores de integridad siguiendo el patrón de plantilla.py.
            # Diccionario:
            #   - startswith: método de cadena que verifica si el texto comienza con una frase determinada.
            #   - UNIQUE constraint failed: mensaje con el que SQLite informa la violación de una restricción UNIQUE.
            # ───────────────────────────────────────────────────────────
            if str(error_bd).startswith("UNIQUE constraint failed"):
                # ───────────────────────────────────────────────────────────
                # Elemento:           return False, cls.DUPLICADA
                # Comentario técnico: Devuelve False junto con DUPLICADA si la restricción violada fue la de unicidad.
                # Función técnica:    Traduce la excepción UNIQUE de SQLite al código esperado por el Controlador.
                # Rol arquitectónico: Respuesta de duplicidad en la capa Modelo.
                # Diccionario:
                #   - cls.DUPLICADA: código de control que identifica un intento duplicado de compra.
                # ───────────────────────────────────────────────────────────
                return False, cls.DUPLICADA

            # ───────────────────────────────────────────────────────────
            # Elemento:           return False, cls.ERROR_BD
            # Comentario técnico: Devuelve False junto con ERROR_BD ante cualquier otro error de integridad.
            # Función técnica:    Reporta fallo de base de datos cuando falla una clave foránea u otra restricción distinta de UNIQUE.
            # Rol arquitectónico: Respuesta controlada de error técnico en la capa Modelo.
            # Diccionario:
            #   - cls.ERROR_BD: código que informa un error técnico de base de datos.
            # ───────────────────────────────────────────────────────────
            return False, cls.ERROR_BD

        # ───────────────────────────────────────────────────────────
        # Elemento:           except sqlite3.Error as error_bd:
        # Comentario técnico: Captura cualquier otro error general de SQLite que ocurra durante la operación.
        # Función técnica:    Atiende fallos técnicos no cubiertos por IntegrityError (tabla faltante, bloqueo o E/S).
        # Rol arquitectónico: Manejador general de excepciones de persistencia en la capa Modelo.
        # Diccionario:
        #   - sqlite3.Error: clase padre de todas las excepciones técnicas de SQLite.
        # ───────────────────────────────────────────────────────────
        except sqlite3.Error as error_bd:
            # ───────────────────────────────────────────────────────────
            # Elemento:           print(f"# Error de base de datos al registrar compra: {error_bd}")
            # Comentario técnico: Imprime en consola el mensaje técnico de la falla de SQLite.
            # Función técnica:    Permite depurar fallos de base de datos sin mostrar detalles internos en la vista.
            # Rol arquitectónico: Registro técnico de errores en la capa Modelo.
            # Diccionario:
            #   - depuración: revisión técnica destinada a localizar y corregir fallos del programa.
            # ───────────────────────────────────────────────────────────
            print(f"# Error de base de datos al registrar compra: {error_bd}")

            # ───────────────────────────────────────────────────────────
            # Elemento:           if conexion:
            # Comentario técnico: Comprueba si la conexión fue abierta antes de revertir la transacción.
            # Función técnica:    Evita errores al ejecutar rollback cuando el fallo ocurrió al abrir la conexión.
            # Rol arquitectónico: Validación defensiva previa al ROLLBACK en la capa Modelo.
            # Diccionario:
            #   - conexion: variable que almacena la conexión abierta o None si falló la apertura.
            # ───────────────────────────────────────────────────────────
            if conexion:
                # ───────────────────────────────────────────────────────────
                # Elemento:           conexion.rollback()
                # Comentario técnico: Ejecuta ROLLBACK para cancelar la transacción fallida en la base de datos.
                # Función técnica:    Restaura el estado previo limpio en SQLite tras el error técnico.
                # Rol arquitectónico: Paso de reversión del diagrama de actividades en la capa Modelo.
                # Diccionario:
                #   - ROLLBACK: instrucción que anula los cambios pendientes dentro de una transacción.
                # ───────────────────────────────────────────────────────────
                conexion.rollback()

            # ───────────────────────────────────────────────────────────
            # Elemento:           return False, cls.ERROR_BD
            # Comentario técnico: Finaliza devolviendo False y el código ERROR_BD tras ejecutar ROLLBACK.
            # Función técnica:    Informa al Controlador que ocurrió un error de base de datos durante el registro.
            # Rol arquitectónico: Salida final por fallo técnico en la capa Modelo.
            # Diccionario:
            #   - cls.ERROR_BD: código de control que identifica una falla de base de datos.
            # ───────────────────────────────────────────────────────────
            return False, cls.ERROR_BD

        # ───────────────────────────────────────────────────────────
        # Elemento:           finally:
        # Comentario técnico: Define el bloque final que corre siempre tras concluir try o cualquiera de los except.
        # Función técnica:    Garantiza que la conexión con SQLite se cierre sin importar el resultado del método.
        # Rol arquitectónico: Liberación obligatoria de recursos en la capa Modelo.
        # Diccionario:
        #   - finally: cláusula de Python que siempre se ejecuta al salir de un bloque try/except.
        # ───────────────────────────────────────────────────────────
        finally:
            # ───────────────────────────────────────────────────────────
            # Elemento:           if conexion:
            # Comentario técnico: Evalúa si existe una conexión abierta pendiente de cierre.
            # Función técnica:    Previene invocar close() cuando conexion sigue valiendo None.
            # Rol arquitectónico: Guardia segura de cierre en la capa Modelo.
            # Diccionario:
            #   - guardia: comprobación previa que evita ejecutar una acción sobre un objeto nulo.
            # ───────────────────────────────────────────────────────────
            if conexion:
                # ───────────────────────────────────────────────────────────
                # Elemento:           conexion.close()
                # Comentario técnico: Cierra la conexión con el archivo de base de datos SQLite.
                # Función técnica:    Libera el recurso de conexión al finalizar el proceso de registro.
                # Rol arquitectónico: Cierre limpio del acceso a datos en la capa Modelo.
                # Diccionario:
                #   - close(): método que finaliza la conexión abierta con SQLite.
                # ───────────────────────────────────────────────────────────
                conexion.close()

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod
    # Comentario técnico: Decorador que vincula es_comprador directamente con la clase Compra.
    # Función técnica:    Permite verificar la propiedad de una compra llamando a Compra.es_comprador(...).
    # Rol arquitectónico: Servicio de verificación de propiedad en la capa Modelo (CU-07).
    # Diccionario:
    #   - @classmethod: decorador que define un método asociado a la clase y no solo a una instancia.
    # ───────────────────────────────────────────────────────────
    @classmethod
    # ───────────────────────────────────────────────────────────
    # Elemento:           def es_comprador(cls, usuario_id, compra_id):
    # Comentario técnico: Define el método que verifica si una compra específica pertenece al usuario indicado.
    # Función técnica:    Consulta en la tabla compras si existe el registro con id = compra_id y usuario_id = usuario_id.
    # Rol arquitectónico: Validación de autorización de propiedad en la capa Modelo para el Controlador.
    # Diccionario:
    #   - compra_id: identificador único del registro en la tabla compras.
    #   - usuario_id: identificador del usuario cuya propiedad sobre la compra se desea comprobar.
    # ───────────────────────────────────────────────────────────
    def es_comprador(cls, usuario_id, compra_id):
        # ───────────────────────────────────────────────────────────
        # Elemento:           from database.conexion import obtener_conexion
        # Comentario técnico: Importa localmente la función que abre la conexión con la base de datos.
        # Función técnica:    Mantiene el mismo patrón de importación local usado en toda la capa Modelo.
        # Rol arquitectónico: Conexión desacoplada entre el Modelo Compra y el módulo de base de datos.
        # Diccionario:
        #   - importación local: importación realizada dentro del método para evitar ciclos entre archivos.
        # ───────────────────────────────────────────────────────────
        from database.conexion import obtener_conexion

        # ───────────────────────────────────────────────────────────
        # Elemento:           conexion = None
        # Comentario técnico: Inicializa la variable conexion en None antes del bloque vigilado.
        # Función técnica:    Permite comprobar en finally si la conexión llegó a abrirse.
        # Rol arquitectónico: Manejo seguro de ciclo de vida de la conexión en la capa Modelo.
        # Diccionario:
        #   - None: valor nulo inicial antes de abrir el canal de base de datos.
        # ───────────────────────────────────────────────────────────
        conexion = None

        # ───────────────────────────────────────────────────────────
        # Elemento:           try:
        # Comentario técnico: Inicia el bloque protegido para consultar la propiedad de la compra en SQLite.
        # Función técnica:    Permite atrapar errores de base de datos y devolver ERROR_BD de forma controlada.
        # Rol arquitectónico: Control de excepciones técnicas en la capa Modelo.
        # Diccionario:
        #   - try: bloque de instrucciones vigiladas por si ocurre una excepción.
        # ───────────────────────────────────────────────────────────
        try:
            # ───────────────────────────────────────────────────────────
            # Elemento:           conexion = obtener_conexion()
            # Comentario técnico: Abre la conexión con SQLite mediante la función central del proyecto.
            # Función técnica:    Prepara el canal de lectura hacia la tabla compras.
            # Rol arquitectónico: Acceso estandarizado a persistencia desde la capa Modelo.
            # Diccionario:
            #   - obtener_conexion(): llamada a la función que crea y configura la conexión SQLite.
            # ───────────────────────────────────────────────────────────
            conexion = obtener_conexion()

            # ───────────────────────────────────────────────────────────
            # Elemento:           cursor = conexion.cursor()
            # Comentario técnico: Crea el cursor asociado a la conexión abierta.
            # Función técnica:    Habilita la ejecución de la consulta parametrizada de propiedad.
            # Rol arquitectónico: Mensajero de órdenes SQL en la capa Modelo.
            # Diccionario:
            #   - cursor: objeto de SQLite que ejecuta consultas y obtiene las filas resultantes.
            # ───────────────────────────────────────────────────────────
            cursor = conexion.cursor()

            # ───────────────────────────────────────────────────────────
            # Elemento:           sql = "SELECT id FROM compras WHERE id = ? AND usuario_id = ?"
            # Comentario técnico: Define la consulta parametrizada que valida que la compra pertenezca al usuario.
            # Función técnica:    Filtra simultáneamente por la clave primaria id de la compra y por usuario_id con marcadores ?.
            # Rol arquitectónico: Verificación segura de propiedad de registro en la capa Modelo.
            # Diccionario:
            #   - WHERE: cláusula SQL que filtra únicamente las filas que cumplen la condición.
            #   - ?: marcador de parámetro seguro para evitar inyección SQL.
            # ───────────────────────────────────────────────────────────
            sql = "SELECT id FROM compras WHERE id = ? AND usuario_id = ?"

            # ───────────────────────────────────────────────────────────
            # Elemento:           cursor.execute(sql, (compra_id, usuario_id))
            # Comentario técnico: Ejecuta la consulta enlazando compra_id y usuario_id en el orden exacto de los marcadores.
            # Función técnica:    Evita concatenar valores en la cadena SQL y pasa los datos en una tupla segura.
            # Rol arquitectónico: Ejecución protegida de consulta de propiedad en la capa Modelo.
            # Diccionario:
            #   - (compra_id, usuario_id): tupla ordenada según la aparición de los signos ? en sql.
            # ───────────────────────────────────────────────────────────
            cursor.execute(sql, (compra_id, usuario_id))

            # ───────────────────────────────────────────────────────────
            # Elemento:           fila = cursor.fetchone()
            # Comentario técnico: Lee la fila resultante de la consulta o None si la compra no pertenece al usuario.
            # Función técnica:    Obtiene el resultado mínimo necesario para determinar la propiedad.
            # Rol arquitectónico: Lectura puntual desde SQLite en la capa Modelo.
            # Diccionario:
            #   - fetchone(): recupera el primer registro coincidente o None.
            # ───────────────────────────────────────────────────────────
            fila = cursor.fetchone()

            # ───────────────────────────────────────────────────────────
            # Elemento:           return True, fila is not None
            # Comentario técnico: Devuelve éxito de consulta y el valor booleano que indica si el usuario es el comprador.
            # Función técnica:    Retorna (True, True) cuando el usuario es propietario de esa compra y (True, False) en caso contrario.
            # Rol arquitectónico: Respuesta booleana estructurada del Modelo hacia el Controlador.
            # Diccionario:
            #   - fila is not None: expresión lógica verdadera cuando existe coincidencia en la tabla compras.
            # ───────────────────────────────────────────────────────────
            return True, fila is not None

        # ───────────────────────────────────────────────────────────
        # Elemento:           except sqlite3.Error as error_bd:
        # Comentario técnico: Atrapa cualquier error técnico de SQLite ocurrido al comprobar la propiedad de la compra.
        # Función técnica:    Evita fallos no controlados y captura el detalle técnico en error_bd.
        # Rol arquitectónico: Manejo de excepciones de base de datos en la capa Modelo.
        # Diccionario:
        #   - sqlite3.Error: excepción general de errores en la base de datos SQLite.
        # ───────────────────────────────────────────────────────────
        except sqlite3.Error as error_bd:
            # ───────────────────────────────────────────────────────────
            # Elemento:           print(f"# Error al verificar propietario de compra: {error_bd}")
            # Comentario técnico: Muestra el detalle técnico del fallo en la consola del servidor.
            # Función técnica:    Registra el problema técnico para diagnóstico sin filtrarlo a la interfaz.
            # Rol arquitectónico: Trazabilidad de errores técnicos en la capa Modelo.
            # Diccionario:
            #   - consola: salida estándar donde se muestran los mensajes de diagnóstico.
            # ───────────────────────────────────────────────────────────
            print(f"# Error al verificar propietario de compra: {error_bd}")

            # ───────────────────────────────────────────────────────────
            # Elemento:           return False, cls.ERROR_BD
            # Comentario técnico: Devuelve False acompañado del código de error ERROR_BD.
            # Función técnica:    Comunica al Controlador que no se pudo comprobar la propiedad por fallo técnico.
            # Rol arquitectónico: Respuesta de error técnico estandarizada de la capa Modelo.
            # Diccionario:
            #   - cls.ERROR_BD: código que señala falla en la base de datos.
            # ───────────────────────────────────────────────────────────
            return False, cls.ERROR_BD

        # ───────────────────────────────────────────────────────────
        # Elemento:           finally:
        # Comentario técnico: Inicia el bloque de cierre obligatorio al finalizar la consulta.
        # Función técnica:    Garantiza la liberación de la conexión independientemente del resultado.
        # Rol arquitectónico: Gestión limpia de recursos en la capa Modelo.
        # Diccionario:
        #   - finally: bloque garantizado que se ejecuta siempre al terminar try/except.
        # ───────────────────────────────────────────────────────────
        finally:
            # ───────────────────────────────────────────────────────────
            # Elemento:           if conexion:
            # Comentario técnico: Verifica que conexion tenga un objeto de conexión activo.
            # Función técnica:    Evita intentar cerrar una conexión que nunca llegó a abrirse.
            # Rol arquitectónico: Control preventivo de recursos en la capa Modelo.
            # Diccionario:
            #   - if conexion: evalúa verdadero cuando la conexión existe.
            # ───────────────────────────────────────────────────────────
            if conexion:
                # ───────────────────────────────────────────────────────────
                # Elemento:           conexion.close()
                # Comentario técnico: Cierra la conexión activa con SQLite.
                # Función técnica:    Libera el canal abierto con la base de datos.
                # Rol arquitectónico: Cierre final de acceso a datos en la capa Modelo.
                # Diccionario:
                #   - close(): orden que cierra la conexión SQLite.
                # ───────────────────────────────────────────────────────────
                conexion.close()

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod
    # Comentario técnico: Decorador que vincula obtener_compra_para_descarga directamente a la clase Compra.
    # Función técnica:    Permite consultar el registro de compra de un usuario para una plantilla sin instanciar previamente.
    # Rol arquitectónico: Servicio de consulta para autorización de descarga en la capa Modelo (CU-07).
    # Diccionario:
    #   - @classmethod: decorador que entrega la clase cls como primer parámetro del método.
    # ───────────────────────────────────────────────────────────
    @classmethod
    # ───────────────────────────────────────────────────────────
    # Elemento:           def obtener_compra_para_descarga(cls, usuario_id, plantilla_id):
    # Comentario técnico: Consulta la compra realizada por un usuario sobre una plantilla para validar autorización de descarga.
    # Función técnica:    Lee las columnas reales de compras mediante SQL parametrizado y devuelve un diccionario o código de control.
    # Rol arquitectónico: Consulta de autorización de descarga en la capa Modelo sin manipular archivos ni Flask.
    # Diccionario:
    #   - obtener_compra_para_descarga: método que recupera los datos de la compra del usuario para esa plantilla.
    #   - autorización de descarga: comprobación de que el usuario adquirió la plantilla antes de permitir descargarla.
    # ───────────────────────────────────────────────────────────
    def obtener_compra_para_descarga(cls, usuario_id, plantilla_id):
        # ───────────────────────────────────────────────────────────
        # Elemento:           from database.conexion import obtener_conexion
        # Comentario técnico: Importa localmente la función que abre la conexión con SQLite.
        # Función técnica:    Previene importaciones circulares manteniendo el patrón de plantilla.py.
        # Rol arquitectónico: Enlace entre el Modelo Compra y la capa de persistencia.
        # Diccionario:
        #   - obtener_conexion: función del proyecto que abre la base de datos SQLite.
        # ───────────────────────────────────────────────────────────
        from database.conexion import obtener_conexion

        # ───────────────────────────────────────────────────────────
        # Elemento:           conexion = None
        # Comentario técnico: Inicializa la variable conexion en None antes del bloque vigilado.
        # Función técnica:    Permite al bloque finally verificar si la conexión fue abierta antes de cerrarla.
        # Rol arquitectónico: Apoyo para el cierre seguro de recursos en la capa Modelo.
        # Diccionario:
        #   - None: indica que todavía no hay conexión abierta.
        # ───────────────────────────────────────────────────────────
        conexion = None

        # ───────────────────────────────────────────────────────────
        # Elemento:           try:
        # Comentario técnico: Abre el bloque protegido para consultar el registro de compra en SQLite.
        # Función técnica:    Permite capturar errores técnicos de base de datos sin romper la ejecución.
        # Rol arquitectónico: Manejo controlado de fallos técnicos en la capa Modelo.
        # Diccionario:
        #   - try: bloque que vigila las operaciones que pueden producir excepciones.
        # ───────────────────────────────────────────────────────────
        try:
            # ───────────────────────────────────────────────────────────
            # Elemento:           conexion = obtener_conexion()
            # Comentario técnico: Abre la conexión con la base de datos configurada con claves foráneas y sqlite3.Row.
            # Función técnica:    Establece el canal de lectura hacia la tabla compras.
            # Rol arquitectónico: Acceso a datos desde la capa Modelo.
            # Diccionario:
            #   - conexion: objeto que representa la sesión activa con SQLite.
            # ───────────────────────────────────────────────────────────
            conexion = obtener_conexion()

            # ───────────────────────────────────────────────────────────
            # Elemento:           cursor = conexion.cursor()
            # Comentario técnico: Crea el cursor para ejecutar la consulta de lectura en SQLite.
            # Función técnica:    Prepara el objeto encargado de enviar la sentencia SELECT y traer el resultado.
            # Rol arquitectónico: Ejecutor de consultas de la capa Modelo.
            # Diccionario:
            #   - cursor: objeto que ejecuta sentencias SQL sobre la conexión.
            # ───────────────────────────────────────────────────────────
            cursor = conexion.cursor()

            # ───────────────────────────────────────────────────────────
            # Elemento:           sql = "SELECT id, usuario_id, plantilla_id, precio_pagado, fecha_compra FROM compras WHERE usuario_id = ? AND plantilla_id = ?"
            # Comentario técnico: Define la consulta parametrizada que obtiene los datos de la compra del usuario para la plantilla.
            # Función técnica:    Selecciona los cinco campos reales de la tabla compras filtrando por usuario_id y plantilla_id con ?.
            # Rol arquitectónico: Consulta segura de respaldo para autorización de descarga en la capa Modelo.
            # Diccionario:
            #   - precio_pagado: valor pagado guardado en la fila de la compra.
            #   - fecha_compra: fecha y hora en que se registró la compra.
            # ───────────────────────────────────────────────────────────
            sql = "SELECT id, usuario_id, plantilla_id, precio_pagado, fecha_compra FROM compras WHERE usuario_id = ? AND plantilla_id = ?"

            # ───────────────────────────────────────────────────────────
            # Elemento:           cursor.execute(sql, (usuario_id, plantilla_id))
            # Comentario técnico: Ejecuta la consulta parametrizada pasando usuario_id y plantilla_id como tupla segura.
            # Función técnica:    Enlaza ambos identificadores en los marcadores ? sin concatenar texto SQL.
            # Rol arquitectónico: Lectura protegida contra inyección SQL en la capa Modelo.
            # Diccionario:
            #   - execute: método que ejecuta la sentencia SQL con los parámetros suministrados.
            # ───────────────────────────────────────────────────────────
            cursor.execute(sql, (usuario_id, plantilla_id))

            # ───────────────────────────────────────────────────────────
            # Elemento:           fila = cursor.fetchone()
            # Comentario técnico: Recupera la fila de la compra si existe, o None si el usuario no ha comprado esa plantilla.
            # Función técnica:    Obtiene el registro único permitido por la restricción UNIQUE(usuario_id, plantilla_id).
            # Rol arquitectónico: Lectura puntual de compra autorizada en la capa Modelo.
            # Diccionario:
            #   - fetchone: método del cursor que devuelve una única fila o None.
            # ───────────────────────────────────────────────────────────
            fila = cursor.fetchone()

            # ───────────────────────────────────────────────────────────
            # Elemento:           if fila is None:
            # Comentario técnico: Comprueba si la consulta no encontró ninguna compra para esa combinación.
            # Función técnica:    Permite responder con NO_EXISTE cuando el usuario no tiene derecho de descarga sobre la plantilla.
            # Rol arquitectónico: Control de ausencia de compra autorizada en la capa Modelo.
            # Diccionario:
            #   - is None: verifica si la consulta no arrojó ningún registro.
            # ───────────────────────────────────────────────────────────
            if fila is None:
                # ───────────────────────────────────────────────────────────
                # Elemento:           return False, cls.NO_EXISTE
                # Comentario técnico: Devuelve False junto con NO_EXISTE al no existir compra asociada.
                # Función técnica:    Informa al Controlador que el usuario no registra compra para esa plantilla.
                # Rol arquitectónico: Salida controlada por inexistencia de compra en la capa Modelo.
                # Diccionario:
                #   - cls.NO_EXISTE: código que indica que la compra solicitada no existe.
                # ───────────────────────────────────────────────────────────
                return False, cls.NO_EXISTE

            # ───────────────────────────────────────────────────────────
            # Elemento:           compra = {"id": fila["id"], "usuario_id": fila["usuario_id"], "plantilla_id": fila["plantilla_id"], "precio_pagado": fila["precio_pagado"], "fecha_compra": fila["fecha_compra"]}
            # Comentario técnico: Construye un diccionario estándar de Python con las cinco columnas de la fila encontrada.
            # Función técnica:    Desacopla la estructura sqlite3.Row entregando datos simples al Controlador.
            # Rol arquitectónico: Conversión de entidad de base de datos a estructura estándar en la capa Modelo.
            # Diccionario:
            #   - diccionario: colección de pares clave-valor que organiza los datos de la compra.
            #   - fila["columna"]: lectura de un campo específico dentro de una fila sqlite3.Row.
            # ───────────────────────────────────────────────────────────
            compra = {"id": fila["id"], "usuario_id": fila["usuario_id"], "plantilla_id": fila["plantilla_id"], "precio_pagado": fila["precio_pagado"], "fecha_compra": fila["fecha_compra"]}

            # ───────────────────────────────────────────────────────────
            # Elemento:           return True, compra
            # Comentario técnico: Devuelve True junto con el diccionario que contiene los datos de la compra encontrada.
            # Función técnica:    Entrega al Controlador la evidencia de compra para continuar con la autorización de descarga.
            # Rol arquitectónico: Respuesta exitosa de consulta de la capa Modelo hacia el Controlador.
            # Diccionario:
            #   - compra: diccionario con id, usuario_id, plantilla_id, precio_pagado y fecha_compra.
            # ───────────────────────────────────────────────────────────
            return True, compra

        # ───────────────────────────────────────────────────────────
        # Elemento:           except sqlite3.Error as error_bd:
        # Comentario técnico: Captura cualquier error técnico de SQLite ocurrido durante la consulta de descarga.
        # Función técnica:    Evita caídas inesperadas del sistema ante errores de base de datos.
        # Rol arquitectónico: Manejo controlado de errores técnicos en la capa Modelo.
        # Diccionario:
        #   - sqlite3.Error: excepción general emitida por SQLite cuando falla una operación.
        # ───────────────────────────────────────────────────────────
        except sqlite3.Error as error_bd:
            # ───────────────────────────────────────────────────────────
            # Elemento:           print(f"# Error al consultar compra para descarga: {error_bd}")
            # Comentario técnico: Imprime el detalle técnico del error en la consola de ejecución.
            # Función técnica:    Proporciona registro técnico de diagnóstico sin exponer datos internos al usuario.
            # Rol arquitectónico: Trazabilidad técnica de fallos en la capa Modelo.
            # Diccionario:
            #   - f-string: texto que permite incrustar el valor de error_bd entre llaves.
            # ───────────────────────────────────────────────────────────
            print(f"# Error al consultar compra para descarga: {error_bd}")

            # ───────────────────────────────────────────────────────────
            # Elemento:           return False, cls.ERROR_BD
            # Comentario técnico: Devuelve False acompañado del código de control ERROR_BD.
            # Función técnica:    Notifica al Controlador que la verificación de compra falló por error de base de datos.
            # Rol arquitectónico: Respuesta de error técnico estandarizada en la capa Modelo.
            # Diccionario:
            #   - cls.ERROR_BD: constante de la clase Compra que representa fallo en la base de datos.
            # ───────────────────────────────────────────────────────────
            return False, cls.ERROR_BD

        # ───────────────────────────────────────────────────────────
        # Elemento:           finally:
        # Comentario técnico: Define el bloque final que se ejecuta siempre al terminar la consulta.
        # Función técnica:    Asegura el cierre de la conexión sin importar si la consulta tuvo éxito o falló.
        # Rol arquitectónico: Liberación segura de recursos en la capa Modelo.
        # Diccionario:
        #   - finally: bloque obligatorio que se ejecuta pase lo que pase dentro del try.
        # ───────────────────────────────────────────────────────────
        finally:
            # ───────────────────────────────────────────────────────────
            # Elemento:           if conexion:
            # Comentario técnico: Verifica si la conexión llegó a abrirse antes de cerrarla.
            # Función técnica:    Evita errores cuando conexion permanece en None.
            # Rol arquitectónico: Validación defensiva previa al cierre de recursos en la capa Modelo.
            # Diccionario:
            #   - if conexion: condición verdadera cuando existe una conexión abierta.
            # ───────────────────────────────────────────────────────────
            if conexion:
                # ───────────────────────────────────────────────────────────
                # Elemento:           conexion.close()
                # Comentario técnico: Cierra la conexión abierta con SQLite.
                # Función técnica:    Libera el acceso al archivo de base de datos tras concluir la consulta.
                # Rol arquitectónico: Finalización limpia de persistencia en la capa Modelo.
                # Diccionario:
                #   - close(): método que cierra el canal de comunicación con la base de datos.
                # ───────────────────────────────────────────────────────────
                conexion.close()

    # >>> INICIO ADENDO INCREMENTO CU-08
    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod def registrar_intento_fallido(cls, usuario_id, plantilla_id, estado):
    # Comentario técnico: Registra un intento de compra no exitoso en la tabla independiente intentos_compra.
    # Función técnica:    Valida estado permitido (NO_APROBADO o EXCEPCION), verifica plantilla ACTIVA y ausencia de compra exitosa previa antes de insertar.
    # Rol arquitectónico: Persistencia de intentos fallidos en la capa Modelo (CU-08).
    # Diccionario:
    #   - intentos_compra: tabla independiente que almacena múltiples intentos fallidos sin restricción UNIQUE.
    #   - NO_APROBADO: estado técnico de pago no procesado.
    #   - EXCEPCION: estado técnico de excepción del sistema.
    # ───────────────────────────────────────────────────────────
    @classmethod
    def registrar_intento_fallido(cls, usuario_id, plantilla_id, estado):
        from database.conexion import obtener_conexion
        if estado not in ("NO_APROBADO", "EXCEPCION"):
            return False, None
        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            cursor.execute("SELECT id, estado FROM plantillas WHERE id = ?", (plantilla_id,))
            fila_plantilla = cursor.fetchone()
            if fila_plantilla is None:
                return False, cls.NO_EXISTE
            if fila_plantilla["estado"] != "ACTIVO":
                return False, None
            cursor.execute("SELECT id FROM compras WHERE usuario_id = ? AND plantilla_id = ?", (usuario_id, plantilla_id))
            if cursor.fetchone() is not None:
                return False, cls.DUPLICADA
            cursor.execute("INSERT INTO intentos_compra (usuario_id, plantilla_id, estado) VALUES (?, ?, ?)", (usuario_id, plantilla_id, estado))
            conexion.commit()
            return True, None
        except sqlite3.Error as error_bd:
            print(f"# Error al registrar intento fallido: {error_bd}")
            if conexion:
                conexion.rollback()
            return False, cls.ERROR_BD
        finally:
            if conexion:
                conexion.close()

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod def consultar_historial_cliente(cls, usuario_id, nombre=None, estado=None, orden="DESC"):
    # Comentario técnico: Consulta de forma consolidada las compras exitosas y los intentos fallidos del cliente autenticado.
    # Función técnica:    Ejecuta UNION ALL entre compras e intentos_compra filtrando plantillas ACTIVO y aplicando filtros opcionales parametrizados sin exponer archivo_word.
    # Rol arquitectónico: Consulta principal del Panel del Cliente en la capa Modelo (CU-08).
    # Diccionario:
    #   - UNION ALL: operador SQL que combina filas de dos consultas sin eliminar registros independientes.
    #   - ACTIVO: estado obligatorio de la plantilla para aparecer en el historial (RN04).
    # ───────────────────────────────────────────────────────────
    @classmethod
    def consultar_historial_cliente(cls, usuario_id, nombre=None, estado=None, orden="DESC"):
        from database.conexion import obtener_conexion
        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            sql_base = (
                "SELECT fecha, plantilla_id, plantilla_nombre, estado FROM ("
                "SELECT c.fecha_compra AS fecha, p.id AS plantilla_id, p.nombre AS plantilla_nombre, 'Éxito' AS estado "
                "FROM compras c INNER JOIN plantillas p ON c.plantilla_id = p.id "
                "WHERE c.usuario_id = ? AND p.estado = 'ACTIVO' "
                "UNION ALL "
                "SELECT i.fecha_intento AS fecha, p.id AS plantilla_id, p.nombre AS plantilla_nombre, "
                "CASE i.estado WHEN 'NO_APROBADO' THEN 'No procesado' ELSE 'Excepción del sistema' END AS estado "
                "FROM intentos_compra i INNER JOIN plantillas p ON i.plantilla_id = p.id "
                "WHERE i.usuario_id = ? AND p.estado = 'ACTIVO'"
                ") AS historial"
            )
            condiciones = []
            parametros = [usuario_id, usuario_id]
            nombre_limpio = nombre.strip() if isinstance(nombre, str) else ""
            if len(nombre_limpio) > 0:
                condiciones.append("plantilla_nombre LIKE ? ESCAPE '\\'")
                nombre_escapado = nombre_limpio.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
                parametros.append(f"%{nombre_escapado}%")
            estados_validos = ("Éxito", "No procesado", "Excepción del sistema")
            if estado in estados_validos:
                condiciones.append("estado = ?")
                parametros.append(estado)
            if condiciones:
                sql_base += " WHERE " + " AND ".join(condiciones)
            direccion = "ASC" if isinstance(orden, str) and orden.strip().upper() == "ASC" else "DESC"
            sql_base += f" ORDER BY fecha {direccion}"
            cursor.execute(sql_base, tuple(parametros))
            filas = cursor.fetchall()
            registros = [{"fecha": fila["fecha"], "plantilla_id": fila["plantilla_id"], "plantilla_nombre": fila["plantilla_nombre"], "estado": fila["estado"]} for fila in filas]
            return True, registros
        except sqlite3.Error as error_bd:
            print(f"# Error al consultar historial del cliente: {error_bd}")
            return False, cls.ERROR_BD
        finally:
            if conexion:
                conexion.close()

    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod def validar_descarga_cliente(cls, usuario_id, plantilla_id):
    # Comentario técnico: Verifica compra exitosa, propiedad del usuario y estado ACTIVO de la plantilla antes de autorizar descarga.
    # Función técnica:    Retorna el nombre lógico del archivo Word y nombre comercial únicamente si se cumplen las tres condiciones (RN11).
    # Rol arquitectónico: Validación integral de descarga autorizada en la capa Modelo (CU-08).
    # Diccionario:
    #   - validar_descarga_cliente: método que centraliza la autorización de descarga desde el Panel del Cliente.
    # ───────────────────────────────────────────────────────────
    @classmethod
    def validar_descarga_cliente(cls, usuario_id, plantilla_id):
        from database.conexion import obtener_conexion
        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            sql = (
                "SELECT p.archivo_word, p.nombre "
                "FROM compras c INNER JOIN plantillas p ON c.plantilla_id = p.id "
                "WHERE c.usuario_id = ? AND c.plantilla_id = ? AND p.estado = 'ACTIVO'"
            )
            cursor.execute(sql, (usuario_id, plantilla_id))
            fila = cursor.fetchone()
            if fila is None:
                return False, cls.NO_EXISTE
            return True, {"archivo_word": fila["archivo_word"], "nombre": fila["nombre"]}
        except sqlite3.Error as error_bd:
            print(f"# Error al validar descarga del cliente: {error_bd}")
            return False, cls.ERROR_BD
        finally:
            if conexion:
                conexion.close()
    # <<< FIN ADENDO INCREMENTO CU-08

    # >>> INICIO ADENDO INCREMENTO 9 — Consulta administrativa de compras e intentos (CU-09)
    # ───────────────────────────────────────────────────────────
    # Elemento:           @classmethod def listar_todas_admin(cls, plantilla="", cliente="", estado="Todos", orden="DESC"):
    # Comentario técnico: Consolida todas las compras exitosas y los intentos fallidos de todos los clientes para el Panel del Administrador.
    # Función técnica:    Ejecuta UNION ALL entre compras e intentos_compra con JOIN a usuarios y plantillas (sin filtrar plantillas.estado), aplicando filtros parametrizados y ordenamiento seguro.
    # Rol arquitectónico: Consulta administrativa de solo lectura en la capa Modelo (CU-09).
    # Diccionario:
    #   - UNION ALL: combina las filas de compras e intentos_compra conservando cada evento como una fila independiente.
    #   - lista blanca: conjunto cerrado de valores permitidos para ORDER BY ('ASC' o 'DESC').
    # ───────────────────────────────────────────────────────────
    @classmethod
    def listar_todas_admin(cls, plantilla="", cliente="", estado="Todos", orden="DESC"):
        from database.conexion import obtener_conexion
        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            sql_base = (
                "SELECT fecha, cliente_nombre, cliente_correo, plantilla_nombre, estado FROM ("
                "SELECT c.fecha_compra AS fecha, u.nombre_completo AS cliente_nombre, u.correo_electronico AS cliente_correo, "
                "p.nombre AS plantilla_nombre, 'Éxito' AS estado "
                "FROM compras c "
                "INNER JOIN usuarios u ON c.usuario_id = u.id "
                "INNER JOIN plantillas p ON c.plantilla_id = p.id "
                "UNION ALL "
                "SELECT i.fecha_intento AS fecha, u.nombre_completo AS cliente_nombre, u.correo_electronico AS cliente_correo, "
                "p.nombre AS plantilla_nombre, "
                "CASE i.estado WHEN 'NO_APROBADO' THEN 'No procesado' ELSE 'Excepción del sistema' END AS estado "
                "FROM intentos_compra i "
                "INNER JOIN usuarios u ON i.usuario_id = u.id "
                "INNER JOIN plantillas p ON i.plantilla_id = p.id"
                ") AS historial_admin"
            )
            condiciones = []
            parametros = []
            plantilla_limpia = plantilla.strip() if isinstance(plantilla, str) else ""
            if len(plantilla_limpia) > 0:
                condiciones.append("plantilla_nombre LIKE ? ESCAPE '\\'")
                plantilla_esc = plantilla_limpia.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
                parametros.append(f"%{plantilla_esc}%")
            cliente_limpio = cliente.strip() if isinstance(cliente, str) else ""
            if len(cliente_limpio) > 0:
                condiciones.append("(cliente_nombre LIKE ? ESCAPE '\\' OR cliente_correo LIKE ? ESCAPE '\\')")
                cliente_esc = cliente_limpio.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
                patron_cliente = f"%{cliente_esc}%"
                parametros.append(patron_cliente)
                parametros.append(patron_cliente)
            estados_validos = ("Éxito", "No procesado", "Excepción del sistema")
            if estado in estados_validos:
                condiciones.append("estado = ?")
                parametros.append(estado)
            if condiciones:
                sql_base += " WHERE " + " AND ".join(condiciones)
            direccion = "ASC" if isinstance(orden, str) and orden.strip().upper() == "ASC" else "DESC"
            sql_base += f" ORDER BY fecha {direccion}"
            cursor.execute(sql_base, tuple(parametros))
            filas = cursor.fetchall()
            registros = [
                {
                    "fecha": fila["fecha"],
                    "cliente_nombre": fila["cliente_nombre"],
                    "cliente_correo": fila["cliente_correo"],
                    "plantilla_nombre": fila["plantilla_nombre"],
                    "estado": fila["estado"],
                }
                for fila in filas
            ]
            return True, registros
        except sqlite3.Error as error_bd:
            print(f"# Error al consultar historial administrativo: {error_bd}")
            return False, cls.ERROR_BD
        finally:
            if conexion:
                conexion.close()
    # <<< FIN ADENDO INCREMENTO 9
