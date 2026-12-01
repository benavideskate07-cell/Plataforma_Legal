# =====================================================
# Archivo: app.py
# Proyecto: Legalis
# Descripcion: Punto de entrada de la aplicacion Flask.
# =====================================================

# ========================================================
# ARCHIVO: app.py
# FUNCION: Impotacion de librerias base del framework
# ========================================================

# Elemento: Librerias principales de Flask
# Funcion:
# - Flask: crea la aplicacion web
# - render_template: renderiza vistas HTML
# - request: captura datos enviados por el cliente
# - redirect y url_for: gestionan redirecciones entre rutas
# - flash: muestra mensajes temporales al usuario
# - session: administra la sesion del usuario autenticado
from flask import Flask,render_template, request, redirect, url_for, flash, session # type: ignore

# =====================================================
# IMPORTS - INCREMENTO: REGISTRAR CLIENTE
# =====================================================

# Elemento: Configuracion de Base de Datos
# Funcion: Importa las rutas necesarias para acceder a la base
# de datos y al esquema SQL utilizado durante la
# inicializacion del sistema
from database.config import RUTA_BD, RUTA_SCHEMA

# Elemento: inicializar_bd
# Funcion: Ejecuta la creacion de la estructura inicial de la
# base de datos a partir del esquema SQL definido por
# el sistema, garantizando la disponibilidad de las
# tablas requeridas para la operacion de Legalis
from database.conexion import inicializar_bd

# Elemento: Usuario
# Funcion: Importa la entidad de logica de negocio responsable
# de encapsular los procesos relacionados con la gestion
# de usuarios, tales como registro, inicio de sesion,
# validaciones de datos, verificacion de credenciales y
# carga de informacion del perfil
from logic.usuario import Usuario

# Elemento: app
# Funcion: Instancia principal del framework Flask. Representa
# la aplicacion web legalis y centraliza ña configuracion,
# definicion de rutas, gestion de peticiones y ejecucion del servidor web
app = Flask(__name__)

# Elemento: secret_key
# Funcion: Define la clave secreta utilizada por Flask para
# proteger la integridad de las sesiones de usuario,
# firmar cookies y garantizar la seguridad de los datos
# almacenados durante la navegacion
# Observacion tecnica: En un entorno de produccion, esta clave no deberia estar escrita
# directamente en el codigo fuente. lo recomendable es almacenarla en variables de entorno o # archivos de configuracion protegidos
app.secret_key = 'Legalis@SENA@2026#PMV'

# Elemento: Inicializaciaon de la Base de datos
# Funcion: Al iniciar la aplicacion, se crea un contexto
# Flask para ejecutar la configuracion inicial de la
# base de datos, garantizando la existencia de las
# tablas y estructuras necesarias para la operacion
# del sistema
with app.app_context() :
    inicializar_bd()

# >>> INICIO ADENDO INCREMENTO 4 — CU-04 Gestionar catálogo (Controlador)

# ───────────────────────────────────────────────────────────
# Elemento:           from controllers.catalogo import catalogo_bp y app.register_blueprint(catalogo_bp)
# Comentario técnico: Trae el grupo de rutas del catálogo y lo conecta a la aplicación.
# Función técnica:    Activar las rutas /gestionar-catalogo/... definidas en controllers/catalogo.py.
# Rol arquitectónico: Une la aplicación con el Controlador del CU-04 (Gestionar catálogo).
# Diccionario:
#   - Blueprint: grupo de rutas que se arma en un archivo aparte y luego se conecta a la aplicación principal.
#   - catalogo_bp: variable que guarda ese grupo.
#   - register_blueprint: orden de Flask que conecta el grupo a la aplicación.
#   - CU-04: caso de uso 4, una tarea que el sistema permite hacer.
#   - Observación: se conecta después de preparar la base de datos.
# ───────────────────────────────────────────────────────────
from controllers.catalogo import catalogo_bp
app.register_blueprint(catalogo_bp)
# <<< FIN ADENDO INCREMENTO 4

# ================================================================
# RUTAS - INCREMENTO: REGISTRAR CLIENTE
# ================================================================

# Elemento: Decorador de Ruta Flask
# Funcion:
# - "/registro": URL asociada al proceso de registro de usuarios
# - "GET": Renderiza el formulario de registro
# - "POST": Recibe, valida y procesa los datos enviados por el
# usuario para crear una nueva cuenta en el sistema
# -"@app-route()": Vincula la funcion que sigue al endpoint
# correspondiente dentro de la aplicacion Flask
@app.route('/registro', methods=['GET', 'POST'])

# "def": Palabra reservada de Python utilizada para definir una funcion
# registro: nombre o identificador de la funcion
# Al estar asociada al decorador @app.route("/regsitro")
# tambien corresponde al nombre del endpoint que Flask
# utiliza para identificar esta ruta
# "()". parentesis que indican los parametros de la funcion
# En este caso estan vacios porque la funcion no recibe
# argumentos directamente desde la URL
# ":": indica el inicio del bloque de instrucciones
# pertenecientes a la funcion
# la intruccion define la funcion "registro", que contiene la
# logica encagada de procesar las solicitudes realizadas sobre
# la ruta /registro
def registro() :

    # "session": Objeto que administra los datos de sesion del usuario
    # "get()": Metodo que recupera un valor almacenado mediante una clave
    # "cliente_id": Clave que identifica al usuario autenticado
    # La instruccion verifica si existe un identificador de usuario
    # almacenada en la sesion actual
    if session.get('cliente_id'):

        # "redirect()": Retornna una respuesta HTTP de redireccion al navegador
        # "url_for()": Busca el endpoint 'inicio' dentro del mapa de rutas
        # de Flask y genera su URL correspondiente
        # inicio: Enpoint asociado a la pagina principal del sistema
        # La instruccion oredena al navegador abandonar la ruta actual y
        # relaizar una nueva solicitud HTTP hacia la URL generada para el endpoint "inicio"
        return redirect(url_for('inicio'))

    # request: objeto de Flask que contien la informacion de la
    # solicitud HTTP enviada por el cliente
    # method: atributo del objeto request que indica el metodo HTTP
    # utilizado para realizar la peticion ("GET","POST", "PUT", "DELETE", etc)
    # get: metodo http utilizad para solicitar recursos o paginas
    # al servidor sin enviar informacion para su procesamiento
    # la instruccion verifica si la solicitud recibida corresponde
    # a una peticion http de tipo get para ejecutar la logica
    # asociada a la visibilizacion inicial de la pagina o formulario
    if request.method == 'GET':
        return render_template('registro.html')

    # request: objeto de Flask que contien la informacion de la
    # solicitud HTTP enviada por el cliente
    # method: atributo del objeto request que indica el metodo HTTP
    # utilizado para realizar la peticion ("GET","POST", "PUT", "DELETE", etc)
    # post: metodo http empleado para enviar datos al seidor
    # con el proposito de ser procesados o almacenados
    # la instruccion verifica si la solicitud recibida corresponde
    # a una peticion http de tipo post lo que indica que el usuario
    # ha enviado informacion desde un formulario u otro mecanismo de captura de datos
    if request.method == 'POST' :

        # "Usuario": Clase importada desde el módulo logic.usuario que
        # representa el modelo de usuario dentro del sistema.
        # "()": Constructor de la clase Usuario utilizado para crear una
        # nueva instancia de la clase.
        # "usuario": Variable que almacena la referencia al objeto Usuario
        # creado en memoria.
        # La instrucción instancia la clase Usuario, inicializa sus
        # atributos definidos en "__init__()" y permite utilizar sus
        # metodos y propiedades durante el proceso de registro
        usuario = Usuario()

        # usuario: Objeto instanciado de la clase Usuario que almacena
        # y gestiona la información relacionada con el usuario.
        # "nombre_completo": Atributo del objeto Usuario destinado a
        # almacenar el nombre completo del usuario.
        # "request.form": Colección de datos enviados mediante un formulario
        # HTML utilizando el método "HTTP POST".
        # get(): Método que recupera el valor asociado a una clave dentro
        # del formulario. Si la clave no existe, retorna el valor
        # por defecto especificado como segundo parámetro.
        # "('nombre_completo', ''): # Busca el campo 'nombre_completo' dentro de los datos 
        # enviados por el formulario. Si el campo no existe, retorna una cadena
        # vacía ('') para evitar errores durante el procesamiento.
        # strip(): Método de cadena que elimina espacios en blanco al 
        # inicio y al final del texto.
        # upper(): Método de cadena que convierte todos los 
        # caracteres alfabéticos a mayúsculas.
        # La instrucción obtiene el nombre completo enviado desde el
        # formulario, elimina espacios innecesarios, lo convierte a
        # mayúsculas y lo asigna al atributo nombre_completo del usuario.
        usuario.nombre_completo = request.form.get('nombre_completo', "").strip().upper()
        usuario.correo_electronico = request.form.get('correo_electronico', "").strip().upper()
        usuario.confirmar_correo = request.form.get('confirmar_correo', "").strip().upper()
        usuario.contrasena_plana = request.form.get('contrasena', "")
        usuario.confirmar_contrasena = request.form.get('confirmar_contrasena', "")
        usuario.rol ="CLIENTE"

        # Se maniene su logica original que aprovecha el "on" / None de HTML
        usuario.aceptacion_terminos = request.form.get('aceptacion_terminos')

        # usuario: Instancia de la clase Usuario que contiene los datos
        # capturados desde el formulario de registro.
        # validar_obligatoriedad(): Método que verifica que los campos
        # obligatorios del objeto Usuario contengan información
        # válida y no se encuentren vacíos.
        # obligatorio: Variable que recibe el resultado de la validación.
        # Generalmente contiene un valor booleano:
        # True si la validación es exitosa, False en caso contrario.
        # vacio: Variable que recibe el mensaje asociado al resultado de
        # la validación, normalmente indicando qué campo obligatorio
        # no cumple la condición requerida.
        # La instrucción ejecuta la validación de obligatoriedad y almacena
        # el resultado y el mensaje retornados por el método.
        obligatorio, vacio= usuario.validar_obligatoriedad()

        # not: Operador logico de negacion que invierte el valor de una
        # expresion boolena. Convierte True en False y False en True
        # obligatorio: Variable boolena que contiene el resultado de la
        # validacion de obligatoriedad realizada previamente
        # La instruccion verifica si la validacion de campos obligatorios
        # ha fallado. Si obligatorio es False, la condicion se evalua
        # como True y se ejecuta el bloque condicional
        if not obligatorio:

            # "flash()": Funcion de Flask que almacena mensajes temporales
            # en la sesion para mostrados al usuario en la siguiente respuesta http
            # vacio: Variable que contiene el mensaje generado por el proceso de validacion
            # "excepcion": Categoria o tipo del mansaje flash utilizada por la interfaz
            # para aplicar formato visual o comportamiento especifico
            # la instruccion registra un mensaje temporal de error para
            # informar al usuario el resultado de la validacion
            flash(vacio, 'excepcion')

            # "return": Palabra reservada de Python utilizada para finalizar
            # la ejecucion de la funcion actual y devolver un valor
            # o una respuesta al codigo que realizo la llamada
            # "redirect()": Funcion de Flask que genera una respuesta HTTP de
            # redireccion para enviar al navegador hacia otra URL
            # "url_for": Funcion de Flask que genera dinamicamente la URL
            # correspondiente a un endpoint registrado
            # "regsitro": Nombre del endpoint asociado a la funcion "regsitro"
            # la instruccion genera la URL del endpoint "registro", crea una
            # respuesta de redireccion HTTP y la devuelve al navegador
            # Como resultado, el usuario es enviado nuevamente a la ruta
            # "/registro"
            return redirect(url_for('registro'))

        # usuario: Instancia de la clase Usuario que contiene los datos
        # capturados desde el formulario de registro
        # "validar_formato_correo": Metodo de la clase Usuario que verifica
        # si el correo electronico cumple el formato basico
        # requerido por el sistema. En la implementacion actual,
        # comprueba la presencia del caracter "@"
        # formato: Variable que recibe el resultado booleano retornado por el metodo
        # True: El formato del correo es valido
        # False: El formato del correo no es valido
        # "no valido": Variable que recibe el segundo valor retornado por el metodo
        # - None: cuando la validacion es correcta
        # - Mensaje de error: cuando la validacion falla
        # "formato, no_valido": Utilizan asignacion multiple para
        # desempaquetar los dos valores retornados para validar_formato_correo
        # La instruccion ejecuta la validacion del formato del correo y
        # almacena por separado el resultado de la validacion y el mensaje correspondiente
        formato, no_valido= usuario.validar_formato_correo()

        # not: Operador logico de negacion que invierte un valor booleano
        # formato: Variable que contiene el resultado de la validacion
        # La instruccion verifica si el resultado de la validacion es False
        # Si formato es False, "not formato" se evalua como True y se
        # ejecuta el bloque condicional
        if not formato:

            # "flash": Funcion de Flash que almacena temporalmente un
            # mensaje en la sesion para ser posteriormente por plantilla
            # "no_valido": Variable que contien el mensaje de error retornado
            # por validar_formato_correo
            # "excepcion": Categoria asignada al mensaje flash para
            # identificarlo como una notificacion de error
            # La instruccion alamacena temporalmente el mensaje de validacion
            # para mostrarlo al usuario en la interfaz
            flash(no_valido, 'excepcion')

            # "flash": Funcion de Flask que almacena temporalmente un
            # mensaje en la sesion para ser recuperado posteriormente por la plantilla
            # "no_valido": VVariable que contiene el mensaje de error retornado
            # por "validar_formato_correo"
            # "excepcion": Categoria asignada al mensaje flash para
            # identificarlo como una notificacion de error
            # La instruccion almacena temporalmente el mensaje de validacion
            # para mostrarlo al usuario en la interfaz
            return redirect(url_for('registro'))

        # usuario: Instancia de la clase Usuario que contiene los datos
        # capturados desde el formulario de registro
        # "validar_coincidencia": Metodo de la clase Usuario que compara
        # el correo electronico con su confirmacion y la contraseña
        # con su respectiva confirmacion
        # coincidencia: Variable que recibe el resultado booleano retornado
        # por el metodo
        # - True: los valores comparados coinciden
        # - False: al menos uno de los valores coinciden
        # "no_coinciden": Variable que recibe el segudo valor retornado
        # por el metodo
        # - None: cuando las comparaciones son correctas
        # - Mensaje de error: cuando existe una diferencia
        # "coincidencia, no_coinciden": Utilizan asignacion multiple para
        # desempaquetar los dos valores retornado por el metodo
        # La instruccion ejecuta la validacion de coincidencia y alamacena
        # por separado el resultado de la comparacion y el mensaje asociadao
        coincidencia, no_coinciden=usuario.validar_coincidencia()

        # not: Operador logico de negacion que invierte un valor booleano
        # de la operacion evaluada
        # formato: Variable que contiene el resultado de la validacion
        # La instruccion verifica si la comparacion fallo. Si coincidencia
        # es False, "not coincidencia" se evalua como True y se
        # ejecuta el bloque condicional
        if not coincidencia:

            # "flash": Funcion de Flash que almacena temporalmente un
            # mensaje en la sesion para ser posteriormente por plantilla
            # "no_coinciden": Variable que contien el mensaje de error retornado
            # por validar_coincidencia cuando existe una diferencia
            # "excepcion": Categoria asignada al mensaje flash para
            # identificarlo como una notificacion de error
            # La instruccion alamacena temporalmente el mensaje de validacion
            # para mostrarlo al usuario en la interfaz
            flash(no_coinciden, 'excepcion')

            # "redirect": Funcion de Flask que generea una respuesta HTTP
            # de redireccion hacia otra ruta
            # "url_for" Funcion que genera dinamicamente la URL asociada
            # al endpoint indicado
            # "registro": Nombre del endpoint correspondiente a la "registro"
            # "return": Finaliza la ejecucion de la funcion actual y devuelve
            # la respuesta de redireccion
            # La instruccion redirige al usuario nuevamente al formulario
            # de registro para corregir los datos que coinciden
            return redirect(url_for('registro'))

        # usuario: Instancia de la clase Usuario que contiene los datos
        # capturados desde el formulario de registro.
        # "validar_long_contrasena()": Método de la clase Usuario que verifica
        # la longitud de la contraseña almacenada en contrasena_plana.
        # La validación comprueba que tenga al menos 8 caracteres.
        # longitud: Variable que recibe el primer valor retornado por el método.
        # - True → la contraseña cumple la longitud mínima.
        # - False → la contraseña tiene menos de 8 caracteres.
        # muy_corta: Variable que recibe el segundo valor retornado por el método.
        # - None → cuando la validación es correcta.
        # - Mensaje de error → cuando la contraseña no cumple la longitud mínima.
        # longitud, muy_corta: Utilizan asignación múltiple para
        # desempaquetar los dos valores retornados por el método.
        # La instrucción ejecuta la validación de longitud de la contraseña
        # y almacena por separado el resultado de la validación y el mensaje asociado.
        longitud, muy_corta=usuario.validar_long_contrasena()

        # not: Operador lógico de negación que invierte el valor booleano
        # de la expresión evaluada.
        # longitud: Variable que contiene el resultado de la validación.
        # La instrucción verifica si la contraseña NO cumple la longitud
        # mínima requerida. Si longitud es False, "not longitud" se evalúa
        # como True y se ejecuta el bloque condicional.
        if not longitud:

            # flash(): Función de Flask que almacena temporalmente un
            # mensaje en la sesión para que pueda ser recuperado
            # posteriormente por la plantilla.
            # "muy_corta": Variable que contiene el mensaje de error retornado
            # por "validar_long_contrasena()".
            # "'excepcion'": Categoría asignada al mensaje flash para
            # identificarlo como una notificación de error.
            # La instrucción almacena temporalmente el mensaje generado
            # por la validación para mostrarlo al usuario
            flash(muy_corta, 'excepcion')

            # redirect(): Función de Flask que genera una respuesta HTTP
            # de redirección hacia otra ruta.
            # "url_for()": Función de Flask que genera dinámicamente la URL
            # correspondiente al endpoint indicado.
            # "'registro'": Nombre del endpoint asociado a la función registro().
            # "return": Finaliza la ejecución de la función actual y devuelve
            # la respuesta de redirección.
            # La instrucción redirige nuevamente al formulario de registro
            # para que el usuario pueda corregir la contraseña.
            return redirect(url_for('registro'))

        # validar_unicidad_correo(): Método que ejecuta una consulta SQL
        # sobre la tabla de usuarios para comprobar la existencia previa del
        # correo electrónico registrado en el objeto Usuario.
        # existe: Variable booleana que almacena el resultado retornado por el método.
        # La instrucción invoca el método de validación y almacena el
        # resultado de la consulta para su posterior evaluación en una estructura condicional.
        existe= usuario.validar_unicidad_correo()

        # if: Estructura condicional que ejecuta el bloque de código
        # únicamente cuando la expresión evaluada es True.
        # La instrucción verifica si el correo electrónico ya existe
        # en el sistema para impedir la creación de cuentas duplicadas.
        # existe: Variable booleana que contiene el resultado de la
        # validación de unicidad del correo electrónico.
        # True indica que el correo ya se encuentra registrado
        # en la base de datos; False indica que está disponible.
        if existe:

            # flash(): Función de Flask que almacena mensajes temporales
            # en la sesión del usuario para ser mostrados en la
            # siguiente respuesta HTTP.
            # 'El Correo electrónico ya se encuentra registrado...':
            # Mensaje informativo que será presentado al usuario.
            # 'excepcion': Categoría asociada al mensaje flash, utilizada
            # por la interfaz para aplicar estilos visuales
            # o identificar el tipo de notificación.
            # La instrucción registra un mensaje de alerta indicando que
            # el correo electrónico ya está registrado en el sistema.
            flash("El Correo elctronico ya se encuentra registrado, ingrese uno diferente", 'excepcion')

            # "redirect()": Función que genera una respuesta HTTP de
            # redirección hacia otra ruta de la aplicación.
            # "url_for()": Función que construye dinámicamente la URL de
            # un endpoint registrado en Flask.
            # "'registro': Nombre del endpoint asociado al formulario de
            # registro de usuarios.
            # "return": Finaliza la ejecución de la función actual y
            # devuelve la respuesta de redirección al cliente.
            # La instrucción redirige al usuario nuevamente al formulario
            # de registro para que ingrese un correo diferente.
            return redirect(url_for('registro'))

        # else: Bloque alternativo de una estructura condicional.
        # Se ejecuta únicamente cuando la condición evaluada
        # en el if anterior resulta False.
        # En este caso, significa que el correo electrónico no existe
        # en la base de datos y el proceso de registro puede continuar.
        else:

            # usuario: Instancia de la clase Usuario que contiene los
            # datos validados del formulario.
            # "registrar_usuario()"": Método que inserta un nuevo registro
            # en la tabla usuarios de la base de datos.
            # El método retorna:
            # - True → registro exitoso.
            # - False → error durante la inserción.
            # exito: Variable booleana que almacena el resultado del
            # proceso de registro.
            # La instrucción ejecuta el proceso de persistencia del
            # usuario y almacena el resultado de la operación.
            exito=usuario.registrar_usuario()

            # not: Operador logico que invierte el valor booleano
            # de la expresion evaluada
            # exito: Variable que contiene el resultado retornado
            # por registrar_usuario
            # La instruccion verifica si ocurrio un error durante
            # el proceso de insercion en la base de datos
            if not exito:

                # flash(): Función de Flask que almacena mensajes
                # temporales en la sesión del usuario para ser mostrados en la
                # siguiente respuesta HTTP.
                # 'excepcion': Categoría asociada al mensaje flash
                # La instrucción registra una notificacion de error
                # para informar que el registro no pudo completarse
                flash("Error de conexion con el servidor. Por favor intente mas tarde", 'excepcion')

                # "redirect()": Función que genera una respuesta HTTP
                # "url_for()": Construye  la URL asociada al endpoint indicado
                # "'registro': Endpoint correspondiente al formulario de registro
                # "return": Finaliza la ejecución de la función actual y
                # devuelve la respuesta de redirección al cliente.
                # La instrucción redirige al usuario nuevamente a la pagina
                # de registro para intentar el proceso mas tarde.
                return redirect(url_for('registro'))

            # else: Se ejcuta cuando exito contiene el valor True,
            # indicando que el usuario fue registrado correctamente
            # en la base de datos
            else:

                # "flash": Almacena un mensaje temporal de confirmacion
                # "exito": Categoria utilizada para identificar mensajes
                # de operacion exitosa en la interfaz
                # La instruccion regsitra una notificacion informando que
                # el usuario fue creado correctamente
                flash("!Registro exitoso! Ya puedes iniciar sesion.", 'exito')

                # " render_template()": Funcion de Flask  que procesa una
                # plantilla HTML y genera la respuesta
                # que sera enviada al navegador
                # "registro.html": Archivo de plantilla ubicado en el
                # directorio templates
                # "return": Finaliza la ejecucion de la funcion y devuleve
                # el contenido HTML generado
                # La instruccion renderiza nuevamente la vista de registro
                # para mostrar el mensaje de confirmacion al usuario
                return render_template('registro.html')

# ================================================================
# RUTA: INICIO- INDEX
# ================================================================

@app.route("/")
def inicio():
    return render_template("index.html")

# ================================================================
# RUTA: PREGUNTAS FRECUENTES
# ================================================================

# "@app.rour": Decorador de Flask utilizado para registrar una
# regla de enrutamiento dentro de la aplicacion
# "/preguntas": Ruta o URL asociada a la vista de preguntas frecuentes
# La instruccion vincula la URL /preguntas con la funcion
# "preguntas", permitiendo que Flask invoque dicha funcion cuando
# recibe una solicitud HTTP dirigida a esta ruta
@app.route("/preguntas")

# "def": Palabra reservada de Python utilizada para definir una funcion
# preguntas: Nombre de la funcion y nombre del endpoint que Flask
# utilizara para identificar esta ruta
# "()": Indica que la funcion no recibe parametros directamente
# La funcion contiene la logica que procesa la solicitud realizada
# sobre la ruta "/preguntas"
def preguntas():

    # "return": Palabra reservada de Python que finaliza la ejecucion
    # de la funcion y devuelve una respuesta al cliente
    # "render_template": Funcion de Flask que busca una plantilla
    # HTML dentro del directorio "templates",
    # procesa mediante Jinja2 y genera una
    # respuesta HTML
    # "preguntas.html": Nombre del archivo de plantilla que contiene
    # el contenido de la vista de preguntas
    # La instruccion procesa la plantilla "preguntas.html" y devuelve
    # el HTML generado como respuesta HTTP al navegador
    return render_template("preguntas.html")

# ==============================================================
# RUTA: QUIENES SOMOS (IDENTIDAD INSTITUCIONAL)
# ==============================================================

# "@app.route": Decorador de Flask utilizado para registrar una
# regla de enrutamiento dentro de la aplicacion
# "/nosotros": Ruta o URL asociada a la vista institucional "Quienes somos"
# La instruccion vincula la URL "/nosotros" con la funcion
# "nosotros" permitiendo que Flask invoque dicha funcion cuando
# recibe una solicitud HTTP dirgida a esta ruta
@app.route("/nosotros")

# def: Palabra reservada de Python utilizada para definir una funcion
# nosotros: Nombre de la funcion y nombre del endpoint que Flask
# utilizara para identificar esta ruta
# "()": Indica que la funcion no recibe parametros directamente
# La funcion contiene la logica que procesa la solicitud realizada
# sobre la ruta "/nosotros"
def nosotros ():

    # "return": Palabra reservada de Python que finaliza la ejecucion
    # de la funcion y devuelve una respuesta al cliente
    # "render_template": Funcion de Flask que busca una plantilla
    # HTML dentro del directorio "templates",
    # procesa mediante Jinja2 y genera una
    # respuesta HTML
    # "preguntas.html": Nombre del archivo de plantilla que contiene
    # el contenido de la vista de preguntas
    # La instruccion procesa la plantilla "nosotros.html" y devuelve
    # el HTML generado como respuesta HTTP al navegador
    return render_template("nosotros.html")

# ====================================================
# RUTA: POLITICA DE PRIVACIDAD (LEGAL)
# ====================================================

# "@app.route": Decorador de Flask utilizado para registrar una
# regla de enrutamiento dentro de la aplicacion
# "/privacidad": Ruta o URL asociada a la vista que contiene la
# politica de privacidad del sistema
# La instruccion vincula la URL "/privacidad" con la funcion
# "privacidad()" permitiendo que Flask invoque dicha funcion cuando
# recibe una solicitud HTTP dirgida a esta ruta
@app.route("/privacidad")

# def: Palabra reservada de Python utilizada para definir una funcion
# privacidad: Nombre de la funcion y nombre del endpoint que Flask
# utilizara para identificar esta ruta
# "()": Indica que la funcion no recibe parametros directamente
# La funcion contiene la logica que procesa la solicitud realizada
# sobre la ruta "/privacidad"
def privacidad():

    # "return": Palabra reservada de Python que finaliza la ejecucion
    # de la funcion y devuelve una respuesta al cliente
    # "render_template": Funcion de Flask que busca una plantilla
    # HTML dentro del directorio "templates",
    # procesa mediante Jinja2 y genera una
    # respuesta HTML
    # "privacidad.html": Nombre del archivo de plantilla que contiene
    # el contenido de la vista de preguntas
    # La instruccion procesa la plantilla "privacidad.html" y devuelve
    # el HTML generado como respuesta HTTP al navegador
    return render_template("privacidad.html")

# ==============================================================
# RUTA: TERMINOS Y CONDICIONES (LEGAL)
# ==============================================================

# "@app.route": Decorador de Flask utilizado para registrar una
# regla de enrutamiento dentro de la aplicacion
# "/terminos": Ruta o URL asociada a la vista que contiene la
# politica de privacidad del sistema
# La instruccion vincula la URL "/terminos" con la funcion
# "terminos()" permitiendo que Flask invoque dicha funcion cuando
# recibe una solicitud HTTP dirgida a esta ruta
@app.route("/terminos-y-condiciones")

# def: Palabra reservada de Python utilizada para definir una funcion
# terminos: Nombre de la funcion y nombre del endpoint que Flask
# utilizara para identificar esta ruta
# "()": Indica que la funcion no recibe parametros directamente
# La funcion contiene la logica que procesa la solicitud realizada
# sobre la ruta "/terminos"
def terminos() :

    # "return": Palabra reservada de Python que finaliza la ejecucion
    # de la funcion y devuelve una respuesta al cliente
    # "render_template": Funcion de Flask que busca una plantilla
    # HTML dentro del directorio "templates",
    # procesa mediante Jinja2 y genera una
    # respuesta HTML
    # "privacidad.html": Nombre del archivo de plantilla que contiene
    # el contenido de la vista de preguntas
    # La instruccion procesa la plantilla "terminos.html" y devuelve
    # el HTML generado como respuesta HTTP al navegador
    return render_template("terminos.html")

# ==============================================================
# RUTA: Temporales
# ==============================================================

# "@app.route": Decorador de Flask utilizado para registrar una
# regla de enrutamiento dentro del mapa
# de rutas de la aplicacion
# "/ingreso": Ruta o URL asociada al proceso de autentificacion
# de usuarios dentro del sistema
# "methods": Parametro del decorador que define los metodos HTTP
# permitidos para acceder a esta ruta
# "GET": Metodo HTTP utilizado para solicitar y visualizar recursos
# sin modificar informacion en el servidor. Generalmente se
# emplea para mostrar el formulario de ingreso
# "POST": Metodo HTTP utilizado para enviar datos al servidor con
# el fin de procesarlos. Generalmente se utiliza para enviar
# las credenciales capturadas en el formulario de ingreso
# "GET,POST": Lista de metodos HTTP autorizados para esta ruta
# La instruccion registra la URL "/ingreso" y configura la funcion
# asociada para atender solicitudes de visualizacionGET y
# procesamiento de credenciales POST
@app.route("/ingreso", methods=['GET', 'POST'])

# def: Palabra reservada de Python utilizada para definir una funcion
# Ingreso: Nombre o identificador de la funcion 
# Cuando la funcion esta asociada a un decorador @app.route
# Flask utiliza este nombre como endpoint para referenciar
# las ruta mediante la funcion url_for
# "()": Lista de parametro de la funcion
# En este caso esta vacia porque la funcionno recibe
# argumentos de forma directa
# ":": Indica el inicio del bloque de codigo que
# pertenece a la funcion
# La instruccion declara una funcion denominada "ingreso"
# encargada de procesar las solicitudes HTTP enviadas a la
# ruta asociada por el decorador @app.route()
def ingreso() :

    #Si ya existe una sesion activa, no tiene sentido mostrar
    # el formulario de nuevo - se redirge a la pagina principal
    # "session": Objeto de Flask que administra los datos de sesion
    #            asociados al usuario actual entre diferentes solicitudes HTTP
    # "get": Metodo que recupera el valor almacenado para una clave
    #        especifica dentro de la sesion. Si la clave no existe,
    #        retorna None en lugar de generar una excepcion
    # "cliente_id": Clave utilizada para almacenar el identificador
    #               unico del usuario autenticado
    # La instruccion verifica si existe un identificador de usuario
    # almacenado en la sesion activa. Si existe, significa que el
    # usuario ya inicio sesion en el sistema
    if session.get('cliente_id'):

        # "redirect": Funcion de Flask que generea una respuesta HTTP
        #             de redireccion hacia otra ruta de la aplicacion
        # "url_for" Funcion que localiza un endpoint registrado y
        #           costruye dinamicamente su URL correspondiente
        # "inicio": Nombre del endpoint correspondiente a la "inicio"
        # "return": Finaliza la ejecucion de la funcion actual y devuelve
        #           la respuesta HTTP generada
        # La instruccion redirige al usuario autenticado hacia la
        # pagina principal del sistema, evitando que acceda nuevamente
        # a la vista de ingreso
        return redirect(url_for('inicio'))

    # "request": Objeto de Flask que encapsula la información de la
    #            solicitud HTTP enviada por el cliente al servidor.
    # "method": Atributo del objeto Request que identifica el método
    #           HTTP utilizado en la petición actual.
    # "GET": Método HTTP empleado para solicitar recursos o visualizar
    #        páginas sin enviar datos para procesamiento.
    # La instrucción verifica si la solicitud recibida corresponde
    # a una petición HTTP de tipo GET, lo que normalmente ocurre
    # cuando el usuario accede inicialmente a la URL de ingreso.
    if request.method == 'GET':

        # "render_template()": Función de Flask que carga una plantilla
        #                      HTML desde el directorio templates,
        #                      procesa su contenido y genera la respuesta
        #                      que será enviada al navegador.
        # "'ingreso.html'": Nombre de la plantilla HTML que contiene
        #                   la interfaz de inicio de sesión.
        # "return": Finaliza la ejecución de la función actual y devuelve
        #           la respuesta HTTP generada por Flask.
        # La instrucción renderiza la vista de ingreso y la envía al
        # navegador para que el usuario pueda visualizar el formulario de autenticación.
        return render_template('ingreso.html')

    # "request": Objeto de Flask que contiene la información de la
    #            solicitud HTTP enviada por el cliente.
    # "method": Atributo que indica el método HTTP utilizado en la petición.
    # "POST": Método HTTP empleado para enviar datos al servidor para su procesamiento.
    # La instrucción verifica si la solicitud recibida corresponde
    # a una petición POST, indicando que el usuario envió el
    # formulario de inicio de sesión.
    if request.method == 'POST':

            # "Usuario": Clase que encapsula los atributos y métodos
            #            relacionados con la gestión y validación de usuarios.
            # "Usuario()": Constructor de la clase que crea una nueva
            #              instancia de Usuario e inicializa sus atributos.
            # "usuario": Variable que almacena la referencia al objeto creado.
            # La instrucción instancia un objeto Usuario para almacenar
            # y procesar los datos recibidos desde el formulario.
            usuario = Usuario()

            # "request.form": Colección que contiene los datos enviados
            #                 desde un formulario HTML mediante POST.
            # "get()": Método que recupera el valor asociado a una clave.
            #          Si la clave no existe, retorna el valor por defecto.
            # "'correo_electronico'": Nombre del campo HTML que contiene
            #                         el correo ingresado por el usuario.
            # "''": Valor por defecto retornado si el campo no existe.
            # "strip()": Elimina espacios en blanco al inicio y al final.
            # "upper()": Convierte todos los caracteres alfabéticos a mayúsculas.
            # correo_electronico: Atributo del objeto Usuario destinado a
            #                     almacenar el correo electrónico.
            # La instrucción obtiene el correo enviado desde el formulario,
            # normaliza su formato y lo asigna al atributo correspondiente.
            usuario.correo_electronico = request.form.get(
                'correo_electronico', '').strip().upper()
            usuario.contrasena_plana = request.form.get('contrasena', '')

            # "usuario": Instancia de la clase Usuario que contiene los datos
            #            capturados desde el formulario de ingreso.
            # validar_campos_ingreso(): Método que verifica que los campos
            #                           obligatorios para la autenticación
            #                           (correo electrónico y contraseña)
            #                           contengan información válida.
            # "campos_ok": Variable booleana que recibe el resultado de la validación.
            #              - True → los campos cumplen la validación.
            #              - False → existe al menos un campo inválido o vacío.
            # "mensaje_campos": Variable que recibe el mensaje retornado por
            #                   el método de validación.
            #                   - Contiene None cuando la validación es exitosa.
            #                   - Contiene un mensaje descriptivo cuando ocurre
            #                     un error de validación.
            # campos_ok, mensaje_campos: Utilizan asignación múltiple para
            #                            desempaquetar los valores retornados por el método.
            # La instrucción ejecuta la validación de los campos de ingreso
            # y almacena por separado el estado de la validación y el mensaje asociado al resultado.
            campos_ok, mensaje_campos = usuario.validar_campos_ingreso()

            # "not": Operador lógico que invierte el valor booleano de la expresión evaluada.
            # "campos_ok": Variable que contiene el resultado de la validación.
            # La instrucción verifica si la validación de los campos falló.
            if not campos_ok:

                # "flash()": Función de Flask que almacena mensajes temporales
                #            en la sesión para ser mostrados en la siguiente respuesta HTTP.
                # "mensaje_campos": Texto retornado por el método de validación
                #                   describiendo el error encontrado.
                # "'excepcion'": Categoría asociada al mensaje flash.
                # La instrucción registra una notificación de error para
                # informar al usuario sobre el problema detectado.
                flash(mensaje_campos, 'excepcion')

                # "redirect()": Genera una respuesta HTTP de redirección.
                # "url_for()": Construye dinámicamente la URL asociada a un
                #              endpoint registrado en Flask.
                # "'ingreso'": Endpoint correspondiente a la vista de inicio de sesión.
                # "return": Finaliza la ejecución de la función actual y
                #           devuelve la respuesta HTTP generada.
                # La instrucción redirige al usuario nuevamente al formulario
                # de ingreso para corregir la información suministrada.
                return redirect(url_for('ingreso'))

            # "usuario": Instancia de la clase Usuario que contiene los datos
            #            capturados desde el formulario de ingreso.
            # "validar_formato_correo()": Método que verifica que el valor
            #                             almacenado en correo_electronico tenga un formato
            #                             básico válido, comprobando la presencia del carácter '@'.
            # "formato_ok": Variable booleana que recibe el resultado de la validación.
            #               - True → el correo cumple la validación.
            #               - False → el correo no cumple el formato requerido.
            # "mensaje_formato": Variable que recibe el mensaje retornado po el método.
            #                    - Contiene None cuando la validación es correcta.
            #                    - Contiene el mensaje de error cuando la
            #                      validación falla.
            # formato_ok, mensaje_formato: Utilizan asignación múltiple para
            #         desempaquetar los dos valores retornados por el método.
            # La instrucción ejecuta la validación del formato del correo y
            # almacena por separado el estado de la validación y el mensaje asociado.
            formato_ok, mensaje_formato = usuario.validar_formato_correo()

            # "not": Operador lógico de negación que invierte el valor 
            # booleano de la expresión evaluada.
            # formato_ok: Variable que contiene el resultado de la validación.
            # La instrucción verifica si la validación del formato del correo resultó incorrecta.
            if not formato_ok:

                # "flash()": Función de Flask que almacena un mensaje temporal
                #            en la sesión para ser recuperado y mostrado en una respuesta posterior.
                # "mensaje_formato": Contiene el mensaje generado por el método
                #                    de validación cuando se detecta un error.
                # "'excepcion'": Categoría asignada al mensaje flash para que
                #                la plantilla pueda identificarlo y mostrarlo
                #                como una notificación de error.
                # La instrucción almacena temporalmente el mensaje de error
                # para que sea mostrado al usuario.
                flash(mensaje_formato, 'excepcion')

                # "redirect()": Función de Flask que genera una respuesta HTTP
                #               de redirección hacia otra ruta.
                # "url_for()": Función que obtiene dinámicamente la URL asociada
                #              al endpoint indicado.
                # 'ingreso': Endpoint correspondiente a la función ingreso().
                # return: Finaliza la ejecución de la función actual y devuelve
                #         la respuesta de redirección al navegador.
                # La instrucción redirige al usuario nuevamente al formulario
                # de ingreso para corregir el correo electrónico.
                return redirect(url_for('ingreso'))

            # usuario: Instancia de la clase Usuario que contiene los datos
            #          del usuario capturados desde el formulario.
            # "validar_unicidad_correo()": Método que consulta la base de datos
            #                              SQLite para determinar si el correo electrónico ya
            #                              está registrado en la tabla usuarios.
            # existe: Variable booleana que recibe el resultado retornado por el método.
            #         - True → el correo electrónico ya existe en la base de datos.
            #         - False → el correo electrónico no se encuentra registrado.
            # La instrucción ejecuta la validación de existencia del correo
            # y almacena el resultado en la variable "existe".
            existe = usuario.validar_unicidad_correo()

            # "not": Operador logico de negacion que iniverte el valor booleano
            #        de la expresion evaluada
            # existe: Variable que contiene el resultado de la consulta
            #         realizada por "validar_unicidad_correo()"
            # La instruccion vereifica si el correo NO se encuentra registrado
            # Si "existe" es False, "not existe" se evalua como True y se
            # ejecuta el bloque condicional
            if not existe:

                # flash(): Funcion de Flask que almacena temporalmente
                #          mensaje en la sesion para que pueder ser recuperado
                #          y mostrado posteriormente en la interfaz
                # mensaje: Texto que informa al usuario que el correo ingresado
                #          no se encuentra registrado
                # "'excepcion'": Categoria asignada al mensaje flash para
                #                identificarlo como una notificacion de error
                # La instruccion almacena el mensaje de validacion para mostrarlo al usuario
                flash('El Correo electornico no se encuentra registrado, por favor verifique el correo ingresado', 'excepcion')

                # redirect(): Funcion de Flask que genra una respuesta HTTP
                #             de redireccion hacia otra ruta
                # "url_for()": Funcion que obtiene dinamicamente la URL asociada
                #              al endpoint indicado
                # "'ingreso'": Nombre del endpoint correspondiente a la funcion "ingreso()"
                # "return": Finaliza la ejecucion de la funcion actual y devuelve
                #           La respuesta de redireccion al navegador
                # La instruccion redirge al usuario nuevamente a la ruta
                # de ingreso para que pueda verificar o corregir el correo
                return redirect(url_for ('ingreso'))

            # usuario: Instancia de la clase Usuario que contiene los datos
            #          ingresados por el usuario durante el inicio de sesion
            # "validar_contrasena()": Metodo que consulta el hash de la contraseña
            #          almacenada en la base de datos y compara dicho hash con
            #          la contraseña ingresada utilizando "check_password_hash()"
            # coincide: Variable booleana que recibe el resultado retornado por el metodo
            #           - True: La conttraseña ingresada coincide con el hash almacenado
            #           - False: La contraseña ingresado no coincide o no se
            #                    pudo validar correctamente
            # La instruccion ejecuta la validacion de la contraseña y almacena
            # el resultado booleano para su posterior evaluacion
            coincide = usuario.validar_contrasena()

            # not: Operador logico de negacion que invierte el valor booleano
            #      de la expresion evaluada
            # coincide: Variable que contiene el resultado de la validacion de la contraseña
            # La instruccion verifica si la contraseña NO coincide con el hash
            # almacenado en la base de datos. Si "coincide" es False, "not
            # coincide" se evalua como True y se ejecuta el bloque condicional
            if not coincide:

                # "flash()": Funcion de Flask que almacena temporalmente un
                #            mensaje en la sesion para que pueda  ser recuperado
                #            y mostrado posteriormente en la plantilla
                # mensaje: Texto que informa al usuario que la contraseña
                #          ingresada no es correcta
                # "'excepcion'": Categoria asignada al mensaje flash para
                #                identificarlo como una notificacion de error
                # La instruccion almacena el mensaje que sera mostrado al
                # usuario cuando la validacion de la contraseña falle
                flash('Contraseña incorrecta, por favor verifique la contraseña ingresada', 'excepcion')

                # "redirect()": Funcion de Flask que genera una respuesta HTTP
                #               de redireccion hacia otra ruta de la aplicacion
                # "url_for()": Funcion que construye dinamicamente la URL
                #              correspondiente al endpoint indicado
                # "'ingreso'": Nombre del endpoint asociado a la funcion ingreso()
                # "return": Finaliza la ejecucion de la funcion actual y devuelve
                #           La respuesta HTTP genrada porla redireccion
                # La instruccion redirige al usuario nuevamente al formulario
                # de ingreso para que pueda volver a introducir sus credenciales
                return redirect(url_for('ingreso'))

            # usuario: Instancia de la clase Usuario que contiene los datos
            #          utilizados durante el proceso de atenticacion
            # "verificar_estado_cuenta()": Metodo que consulta en la base de
            #           datos el estado de la cuenta asociada al correo
            #           electronico del usuario
            # activa: Variable boolena que recibe el resultado retornado por el metodo
            #         - True: la cuenta se encuentra en estado "ACTIVO"
            #         - False: La cuenta no se encuentra activa o no pudo
            #           ser validada correctamente
            # La instruccion ejecuta la consulta del estado de la cuenta y
            # almacena el resultado en la variable "activa"
            activa = usuario.verificar_estado_cuenta()

            # not: Operador logico de negacion que invierte el valor
            #      booleano de la expresion evaluada
            # activa: Variable que contiene el resultado de la verificacion
            #         del estado de la cuenta
            # La instruccion verifica si la cuenta NO se encuentra activa
            # Si "activa" es False, "not activa" se evalua como True y se
            # ejecuta el bloque condicional
            if not activa:

                # "flash()": Funcion de Flask que almacena temporalmente un
                #            mensaje en la sesion para que pueda ser recuperado
                #            y mostrado posteriormente en la interfaz
                # "mensaje": Texto que informa al usuario que su cuanto se
                #            encuentra desactivada
                # "'excepcion'": Categoria asignada al mensaje flash para
                #                identificarlo como una notificacion de error
                # La instruccion almacena temporalmente el mensaje que sera
                # mostrado al usuario cuando la cuenta no este activa
                flash('La cuenta se encuentra desactivada. Para mas informacion, comuniquese con el area de soporte.', 'excepcion')

                # "redirect()": Funcion de Flask que genera una respuesta HTPP
                #               de redireccion hacia otra ruta de la aplicacion
                # "url_for()": Funcion que construye dinamicamente la URL
                #              correspondiente al endpoint indicado
                # "'ingreso'": Nombre del endpoint asociado a la funcion ingreso()
                # "return": Finaliza la ejecucion de la funcion actual y devuelve
                #           la respuesta HTPP generada por la redireccion
                # La instruccon redirgie al usuario nuevamente al formulario
                # de ingreso para impedir que continue con la autenticacion
                return redirect(url_for('ingreso'))

            # usuario.cargar_perfil(): Ejecuta el metodo encargado de
            # consultar en la base de datos la informacion del perfil del usuario
            # El metodo carga en el objeto "usuario" los atributos:
            # - id:Identificador unico del usuario
            # - nombre_completo: nombre registrado del usuario
            # - rol: rol asignado dentro del sistema
            # La instruccion actualiza el objeto "usuario" con los datos
            # necesarios para crear posteriormente la sesion del usuario
            usuario.cargar_perfil()

            # session: Objeto de Flask utilizado para alamacenar informacion
            #          asociada a la sesion del usuario entre diferentes solicitudes HTPP
            # cliente_id: Clave de sesion utilizada para almacenar el
            #             identificador unico del usuario autenticado
            # usuario.id: Valor del atributo "id" previamente cargado mediante
            #             el metodo "cargar_perfil()"
            # La instruccion almacena el identificador del usuario dentro de la sesion actual
            session['cliente_id'] = usuario.id

            # cliente_nombre: Clave se sesion utilizada para alamacenar
            #                 el nombre del usuario autenticado
            # usuario.nombre_completo: Valor del atributo que contiene el
            #               nombre completo recupeerado desde la base de datos
            # La instruccion almacena el nombre del usuario en la sesion
            # para poder recuperarla durante las siguiente solicitudes
            session['cliente_nombre'] = usuario.nombre_completo

            # rol: Clave de sesion utilizada para almacenar el rol
            #      asignado al usuario autenticada
            # usuario.rol: Valor del atributo que contiene el rol del usuario,
            #              previamente cargado desde la base de datos
            # La instruccion almacena el rol dentro de la sesion para que
            # pueda ser consultado posteriormente durante la navagacion
            # y el control de acceso
            session['rol'] = usuario.rol

            # f-string: Cadena de texto formateada de Python que peremite
            #           insertar valores de variables o expresiones dentro
            #           del texto utilizando llaves "{}"
            # flash(): Funcion de Flask que almacena temporalmente un mensaje
            #          en la sesion para que pueda ser recuperado y mostrado
            #          posteriormente en una plantilla
            # ususraio.nombre_completo: Atributo del objeto Usurario que contiene
            # el nombre completo recuperado previamente desde la base de datos
            # exito: Categoria asignada al mensaje flash para identificarlo
            #        como una notificacion de operacion exitosa
            # La instruccion construye un mensaje de bienvenida utilizando el
            # nombre del usuario y lo almacena temporalmente en la sesion
            flash(f'!Bienvenido, {usuario.nombre_completo}!', 'exito')

            # redirect(): Funcion de Flask que genera una respuesta HTTP de
            #             redireccion hacia otra ruta de la aplicacion
            # url_for(): Funcion que lcaliza el endpoint especificado y
            #            construye dinamicamente su URL
            # inicio: Nombre del endpoint asociado a la funcion inicio()
            # return: Finaliza la ejecucion de la funcion actual y devuelve
            #         la respuesta HTTP generada por la redireccion
            # La instruccion redirige al usuario hacia la pagina principal
            # despues de completar correctamente el proceso de autenticacion
            return redirect(url_for('inicio'))

# Elemento: @app.route('/cerrar-sesion')
# @pp.route(): Decorador de Flask utilizada para registrar una
#              ruta dentro del sistema de enrutamiento de la aplicacion
# /cerrar-sesion: Ruta o URL asociada al proceso de cierre de
#                 sesion del usuario autenticado
# La instruccion vincula la URL /cerrar-sesion con la funcion
# "cerrar_sesion()", que sera ejecutada cuando el servidor reciba
# una solicitud HTTP dirigida a esta ruta
@app.route("/cerrar-sesion")
# Elemento: def "cerrar_sesion()"
# def: Palabra reservada de python utilizada para definir una funcion
# cerrar_sesion: Nombre de la funcion que actua como endpoint de
#                la ruta /cerrar-sesion
# (): Indica que la funcion no recibe parametros directamente
# La funcion contiene las isntrucciones necesarias para eliminar
# la informacion almacenada en la sesion actual del usuario
def cerrar_sesion():
    # Elemento: session
    # Tipo: SecureCookieSession de Flask
    # Funcion: Objeto utilizafo para almacenar y recuperar datos
    #          asociados a la sesion del usuario entre solicitudes HTTP
    # clear(): Metodo utilizado para eliminar todos los elementos
    #          almacenados en el objeto session
    # La instruccion elimina completamente los datos de la sesion
    # actual, incluyendo las claves "cliente_id", "cliente_nombre" y "rol"
    session.clear()
    # redirect: Funcion de Flask que genera una respuesta HTTP
    #           de redireccion hacia otra ruta de la aplicacion
    # url_for: Funcio que localiza el endpoint especificado y
    #          construye dinamicamente su URL
    # inicio: Nombre del endpoint asociado a la funcion inicio()
    # return: Finaliza la ejecucion de la funcion y devuelve al
    #         navegador la respuesta HTTP generada por redirect()
    # La instruccion redirige al usuario hacia la pagina principal 
    # despues de eliminar los datos de su sesion
    return redirect(url_for('inicio'))
# Element: @app.route('/recuperar')
# @app.route: Decorador de Flask utilizado para registrar una
#             regla de enrutamiento dentro de la aplicacion
# /recuperar: Ruta o URL asociada al proceso de recuperacion
#             de acceso o contraseña del usuario
# La instruccion vincula la URL /recuperar con la funcion
# "/recuperar" que seera ejecutada cuando Flask reciba una
# solicitud HTTP dirigida a esta ruta
@app.route('/recuperar')
# Elemento: def recuperar()
# def: Palabra reservada de Python utilizada para definir una funcion
# recuperar: Nombre de la funcion que actua como endpoint de la
#            ruta /recuperar
# (): Indica que la funcion no recibe parametros directamente
# La funcion contiene las instrucciones necesarias para procesar
# la solicitud realizada sobre la ruta de recuperacion
def recuperar():
    # render_template: Funcion deFlask que localiza una plantila
    #                  HTML dentro del directorio templates,
    #                  procesa su contenido mediante Jinja2 y
    #                  genera la respuesta HTML que sera enviada
    #                  al navegador
    # recuperar.html: Nombre del archivo de plantilla que contien
    #                 la interfaz correspondiente al proceso
    #                 de resuperacion
    # return: Finaliza la ejecucion de la funcion y devuelve como
    #         respuesta HTTP el contendio generado por la plantilla
    # La instruccion carga y muestra la plantilla recuperar.html
    # cuando el usuario accede a la ruta /recuperar
    return render_template('base.html')

# ===========================================================

# "__name__": Variable especial de Python que contiene el nombre
# del modulo que se esta ejecutando
# Cuando el archivo se ejecuta directamente, su valor
# es "__main__"
# "==": Operador de comparacion que verifica si dos valores son iguales
# "__main__": Valor asignado a __name__ cuando este archivo es
# ejecutado directamente por Python
# "if": Estructura condicional que permite ejecutar un bloque de
# codigo unicamente cuando la condicion evaluada es verdadera
# La instruccion verifica si el archivo actual esta siendo
# ejecutado directamente y no importado como modulo desde otro
# archivo
if __name__ == "__main__":

    # "app": Instancia principal de la aplicacion Flask creada
    # anteriormente mediante Flask(__name__)
    # "run": Metodo de la instancia Flask utilizado para iniciar
    # el servidor web de desarrollo
    # "debug": Parametro de configuracion de Flask que activa el
    # modo de depuracion cuando su valor es True
    # En este modo, Flask puede mostrar informacion
    # detallada de errores y reiniciar automaticamente
    # el servidor cuando detecta cambios en el codigo
    # "True": Valor booleano que activa la opcion de depuracion
    # La instruccion inicia el servidor de desarrollo de Flask
    # cuando el archivo se ejecuta directamente
    app.run(debug=True)