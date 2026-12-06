# ═══════════════════════════════════════════════════════════
# ARCHIVO:    controllers/compra.py
# FUNCIÓN:    Blueprint de compra simulada y descarga autorizada de documentos (CU-07)
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# VERSIÓN:    1.0 (Incremento CU-07)
# ═══════════════════════════════════════════════════════════

# ───────────────────────────────────────────────────────────
# Elemento:           import os
# Comentario técnico: Importa el módulo del sistema operativo para comprobar la existencia de archivos en el servidor.
# Función técnica:    Permite construir la ruta segura hacia RUTA_WORD_PRIVADA y verificar si el archivo Word existe antes de enviarlo.
# Rol arquitectónico: Dependencia de apoyo de la capa Controlador para validar archivos privados sin exponer rutas al navegador.
# Diccionario:
#   - os: módulo estándar de Python para operar con rutas y archivos del sistema operativo.
# ───────────────────────────────────────────────────────────
import os

# ───────────────────────────────────────────────────────────
# Elemento:           from flask import Blueprint, flash, make_response, redirect, render_template, request, send_from_directory, session, url_for
# Comentario técnico: Importa las herramientas de Flask necesarias para definir rutas, respuestas, redirecciones, sesión y envío de archivos.
# Función técnica:    Permite coordinar peticiones HTTP GET/POST, mensajes flash y descarga segura desde carpeta privada.
# Rol arquitectónico: Dependencia principal del framework web en la capa Controlador (MVC).
# Diccionario:
#   - Blueprint: agrupador modular de rutas en Flask.
#   - send_from_directory: función de Flask que envía un archivo desde un directorio específico de forma segura.
#   - make_response: convierte una respuesta para poder agregarle cabeceras HTTP.
# ───────────────────────────────────────────────────────────
from flask import Blueprint, current_app, flash, make_response, redirect, render_template, request, send_from_directory, session, url_for  # type: ignore

# ───────────────────────────────────────────────────────────
# Elemento:           from auxiliares_controlador import requiere_sesion
# Comentario técnico: Importa la función de apoyo que verifica si existe una sesión autenticada.
# Función técnica:    Redirige a /ingreso cuando el usuario no ha iniciado sesión, antes de ejecutar cualquier lógica de ruta.
# Rol arquitectónico: Barrera de autenticación obligatoria en la capa Controlador.
# Diccionario:
#   - requiere_sesion: función que devuelve una redirección a ingreso si no hay sesión, o None si está autenticado.
# ───────────────────────────────────────────────────────────
from auxiliares_controlador import requiere_sesion

# ───────────────────────────────────────────────────────────
# Elemento:           from database.config import RUTA_WORD_PRIVADA
# Comentario técnico: Importa la constante con la ruta privada donde se almacenan los archivos Word de las plantillas.
# Función técnica:    Indica la carpeta del servidor desde la cual se envía el documento tras verificar la compra.
# Rol arquitectónico: Conexión segura del Controlador con la configuración de almacenamiento privado.
# Diccionario:
#   - RUTA_WORD_PRIVADA: ruta de la carpeta privada almacen_privado/plantillas_word, inaccesible directamente desde la web.
# ───────────────────────────────────────────────────────────
from database.config import RUTA_WORD_PRIVADA

# ───────────────────────────────────────────────────────────
# Elemento:           from logic.compra import Compra
# Comentario técnico: Importa el Modelo Compra para consultar compras previas, registrar compras y verificar autorización de descarga.
# Función técnica:    Permite delegar toda la lógica de negocio y persistencia de compras a la capa Modelo.
# Rol arquitectónico: Enlace entre la capa Controlador y el Modelo Compra (MVC).
# Diccionario:
#   - Compra: clase del Modelo encargada de las operaciones sobre la tabla compras.
# ───────────────────────────────────────────────────────────
from logic.compra import Compra

# ───────────────────────────────────────────────────────────
# Elemento:           from logic.plantilla import Plantilla
# Comentario técnico: Importa el Modelo Plantilla para validar existencia, estado ACTIVO y obtener el nombre del archivo Word.
# Función técnica:    Permite consultar plantillas activas y cargar datos de la plantilla comprada sin escribir SQL en el controlador.
# Rol arquitectónico: Enlace entre la capa Controlador y el Modelo Plantilla (MVC).
# Diccionario:
#   - Plantilla: clase del Modelo que gestiona el catálogo de plantillas legales.
# ───────────────────────────────────────────────────────────
from logic.plantilla import Plantilla


# ───────────────────────────────────────────────────────────
# Elemento:           compra_bp = Blueprint('compra', __name__)
# Comentario técnico: Crea el Blueprint que agrupa las rutas de compra simulada y descarga de documentos.
# Función técnica:    Permite registrar estas rutas en app.py manteniendo la separación modular en controllers/.
# Rol arquitectónico: Agrupador de rutas del caso de uso CU-07 en la capa Controlador.
# Diccionario:
#   - compra_bp: variable que representa el Blueprint de compras y descargas.
# ───────────────────────────────────────────────────────────
compra_bp = Blueprint('compra', __name__)


# ───────────────────────────────────────────────────────────
# Elemento:           def _convertir_id(texto):
# Comentario técnico: Convierte el parámetro de texto de la URL en un entero positivo válido.
# Función técnica:    Devuelve el número entero si es mayor que cero, o None si el parámetro no es numérico válido.
# Rol arquitectónico: Validación de formato de entrada en la capa Controlador antes de consultar al Modelo.
# Diccionario:
#   - _convertir_id: función auxiliar interna que valida identificadores recibidos en la URL.
# ───────────────────────────────────────────────────────────
def _convertir_id(texto):
    # ───────────────────────────────────────────────────────────
    # Elemento:           if not isinstance(texto, str) or not texto.strip().isdigit():
    # Comentario técnico: Comprueba que el valor recibido sea una cadena compuesta únicamente por dígitos.
    # Función técnica:    Evita errores de conversión al recibir textos no numéricos en la URL.
    # Rol arquitectónico: Validación defensiva de entrada HTTP en la capa Controlador.
    # Diccionario:
    #   - isdigit(): método que verifica si todos los caracteres de un texto son dígitos.
    # ───────────────────────────────────────────────────────────
    if not isinstance(texto, str) or not texto.strip().isdigit():
        # ───────────────────────────────────────────────────────────
        # Elemento:           return None
        # Comentario técnico: Devuelve None cuando el texto no representa un número entero positivo.
        # Función técnica:    Señala a la ruta llamadora que el identificador recibido es inválido.
        # Rol arquitectónico: Salida temprana de validación de entrada.
        # Diccionario:
        #   - None: valor nulo que indica ausencia de identificador válido.
        # ───────────────────────────────────────────────────────────
        return None

    # ───────────────────────────────────────────────────────────
    # Elemento:           valor = int(texto.strip())
    # Comentario técnico: Convierte la cadena limpia a número entero.
    # Función técnica:    Obtiene el identificador numérico para consultar los modelos.
    # Rol arquitectónico: Transformación de parámetro HTTP a entero.
    # Diccionario:
    #   - int(): función que transforma un texto numérico en entero.
    # ───────────────────────────────────────────────────────────
    valor = int(texto.strip())

    # ───────────────────────────────────────────────────────────
    # Elemento:           return valor if valor > 0 else None
    # Comentario técnico: Devuelve el entero solo si es mayor que cero.
    # Función técnica:    Rechaza el valor cero como identificador inválido.
    # Rol arquitectónico: Filtro final de validez del identificador.
    # Diccionario:
    #   - expresión condicional: devuelve valor si cumple valor > 0; de lo contrario, None.
    # ───────────────────────────────────────────────────────────
    return valor if valor > 0 else None


# ───────────────────────────────────────────────────────────
# Elemento:           def _sin_cache(respuesta):
# Comentario técnico: Agrega cabeceras HTTP para impedir que el navegador almacene en caché respuestas protegidas.
# Función técnica:    Configura Cache-Control, Pragma y Expires en la respuesta antes de enviarla al cliente.
# Rol arquitectónico: Protección de privacidad y frescura de respuestas autenticadas en la capa Controlador.
# Diccionario:
#   - caché: memoria temporal del navegador que guarda copias de páginas o archivos descargados.
#   - Cache-Control: cabecera HTTP que indica no almacenar copias en caché.
# ───────────────────────────────────────────────────────────
def _sin_cache(respuesta):
    # ───────────────────────────────────────────────────────────
    # Elemento:           respuesta.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    # Comentario técnico: Indica al navegador y a servidores intermedios que no guarden copia de la respuesta.
    # Función técnica:    Obliga a revalidar siempre la autorización en el servidor.
    # Rol arquitectónico: Cabecera principal anti-caché en la capa Controlador.
    # Diccionario:
    #   - no-store: prohíbe guardar cualquier copia de la respuesta en disco o memoria.
    # ───────────────────────────────────────────────────────────
    respuesta.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'

    # ───────────────────────────────────────────────────────────
    # Elemento:           respuesta.headers['Pragma'] = 'no-cache'
    # Comentario técnico: Agrega compatibilidad anti-caché para clientes HTTP antiguos.
    # Función técnica:    Refuerza la instrucción de no almacenar la respuesta.
    # Rol arquitectónico: Cabecera de respaldo anti-caché en la capa Controlador.
    # Diccionario:
    #   - Pragma: cabecera HTTP heredada para desactivar el almacenamiento en caché.
    # ───────────────────────────────────────────────────────────
    respuesta.headers['Pragma'] = 'no-cache'

    # ───────────────────────────────────────────────────────────
    # Elemento:           respuesta.headers['Expires'] = '0'
    # Comentario técnico: Marca la respuesta como expirada de forma inmediata.
    # Función técnica:    Evita que el navegador reutilice una copia previa.
    # Rol arquitectónico: Cierre de configuración anti-caché en la capa Controlador.
    # Diccionario:
    #   - Expires: cabecera que indica la fecha de vencimiento de una respuesta HTTP.
    # ───────────────────────────────────────────────────────────
    respuesta.headers['Expires'] = '0'

    # ───────────────────────────────────────────────────────────
    # Elemento:           return respuesta
    # Comentario técnico: Devuelve la respuesta HTTP ya configurada con las cabeceras anti-caché.
    # Función técnica:    Entrega el objeto Response listo para ser retornado por Flask.
    # Rol arquitectónico: Salida de la función auxiliar anti-caché.
    # Diccionario:
    #   - Response: objeto de Flask que representa la respuesta HTTP completa.
    # ───────────────────────────────────────────────────────────
    return respuesta


# ───────────────────────────────────────────────────────────
# Elemento:           @compra_bp.route('/comprar-documento/<id_texto>', methods=['GET'])
# Comentario técnico: Asocia la ruta GET /comprar/<id_texto> con la función que abre la página de simulación de compra.
# Función técnica:    Atiende la solicitud de apertura de compra siguiendo el primer diagrama de secuencia de CU-07.
# Rol arquitectónico: Punto de entrada HTTP GET de compra en la capa Controlador.
# Diccionario:
#   - GET: método HTTP utilizado para solicitar y mostrar una página sin modificar datos.
# ───────────────────────────────────────────────────────────
@compra_bp.route('/comprar-documento/<id_texto>', methods=['GET'])
# ───────────────────────────────────────────────────────────
# Elemento:           def abrir_compra(id_texto):
# Comentario técnico: Coordina la validación de sesión, existencia de plantilla activa, verificación de compra previa y renderizado.
# Función técnica:    Protege la ruta con requiere_sesion(), valida la plantilla y bloquea recompras si ya fue adquirida.
# Rol arquitectónico: Controlador del flujo «Abrir página de compra (GET)» de CU-07.
# Diccionario:
#   - abrir_compra: función de vista que prepara la pantalla de simulación de compra.
# ───────────────────────────────────────────────────────────
def abrir_compra(id_texto):
    # ───────────────────────────────────────────────────────────
    # Elemento:           redireccion = requiere_sesion()
    # Comentario técnico: Ejecuta la verificación de sesión autenticada al inicio de la solicitud.
    # Función técnica:    Comprueba si existe cliente_id en session antes de leer parámetros o consultar modelos.
    # Rol arquitectónico: Primera barrera de seguridad obligatoria de la ruta.
    # Diccionario:
    #   - redireccion: resultado de requiere_sesion(); vale None si hay sesión o una redirección si falta.
    # ───────────────────────────────────────────────────────────
    redireccion = requiere_sesion()

    # ───────────────────────────────────────────────────────────
    # Elemento:           if redireccion:
    # Comentario técnico: Verifica si requiere_sesion() devolvió una redirección por falta de sesión.
    # Función técnica:    Detiene la ejecución antes de consultar la base de datos.
    # Rol arquitectónico: Salida temprana de control de acceso.
    # Diccionario:
    #   - if redireccion: condición verdadera cuando el usuario no ha iniciado sesión.
    # ───────────────────────────────────────────────────────────
    if redireccion:
        # ───────────────────────────────────────────────────────────
        # Elemento:           return redireccion
        # Comentario técnico: Redirige al usuario no autenticado a la página de ingreso.
        # Función técnica:    Impide el acceso anónimo a la página de compra.
        # Rol arquitectónico: Respuesta de rechazo por autenticación requerida.
        # Diccionario:
        #   - return: finaliza la función devolviendo la redirección HTTP.
        # ───────────────────────────────────────────────────────────
        return redireccion

    # ───────────────────────────────────────────────────────────
    # Elemento:           usuario_id = session.get('cliente_id')
    # Comentario técnico: Obtiene el identificador del usuario autenticado desde la sesión de Flask.
    # Función técnica:    Recupera el id guardado al iniciar sesión para consultar compras previas.
    # Rol arquitectónico: Identificación del comprador en la capa Controlador.
    # Diccionario:
    #   - cliente_id: clave de sesión donde LEGALIS almacena el id del usuario autenticado.
    # ───────────────────────────────────────────────────────────
    usuario_id = session.get('cliente_id')

    # ───────────────────────────────────────────────────────────
    # Elemento:           plantilla_id = _convertir_id(id_texto)
    # Comentario técnico: Valida y convierte el parámetro de la URL a entero positivo.
    # Función técnica:    Evita consultar el Modelo con identificadores mal formados.
    # Rol arquitectónico: Validación de entrada HTTP en la capa Controlador.
    # Diccionario:
    #   - plantilla_id: identificador numérico de la plantilla que se desea comprar.
    # ───────────────────────────────────────────────────────────
    plantilla_id = _convertir_id(id_texto)

    # ───────────────────────────────────────────────────────────
    # Elemento:           if plantilla_id is None:
    # Comentario técnico: Comprueba si el identificador de plantilla resultó inválido.
    # Función técnica:    Redirige al inicio con un mensaje de error si la URL no contiene un id válido.
    # Rol arquitectónico: Manejo de entrada inválida en la capa Controlador.
    # Diccionario:
    #   - is None: evalúa si _convertir_id devolvió nulo.
    # ───────────────────────────────────────────────────────────
    if plantilla_id is None:
        # ───────────────────────────────────────────────────────────
        # Elemento:           flash("El identificador de la plantilla no es válido.", "error")
        # Comentario técnico: Envía un aviso temporal de error para la siguiente pantalla.
        # Función técnica:    Informa al usuario que el identificador recibido no es válido.
        # Rol arquitectónico: Retroalimentación al usuario desde la capa Controlador.
        # Diccionario:
        #   - flash: función de Flask para almacenar mensajes temporales en sesión.
        # ───────────────────────────────────────────────────────────
        flash("El identificador de la plantilla no es válido.", "error")

        # ───────────────────────────────────────────────────────────
        # Elemento:           return redirect(url_for('documento.inicio'))
        # Comentario técnico: Redirige a la página principal del catálogo público.
        # Función técnica:    Evita continuar con una petición inválida.
        # Rol arquitectónico: Redirección de salida controlada.
        # Diccionario:
        #   - url_for: calcula la URL de la ruta documento.inicio.
        # ───────────────────────────────────────────────────────────
        return redirect(url_for('documento.inicio'))

    # ───────────────────────────────────────────────────────────
    # Elemento:           exito_plt, resultado_plt = Plantilla.obtener_activa_por_id(plantilla_id)
    # Comentario técnico: Consulta al Modelo Plantilla para verificar que exista y se encuentre en estado ACTIVO.
    # Función técnica:    Obtiene los datos públicos de la plantilla o el código de error correspondiente.
    # Rol arquitectónico: Delegación de consulta de producto al Modelo Plantilla.
    # Diccionario:
    #   - obtener_activa_por_id: método de clase de Plantilla que devuelve (True, dict) solo si está ACTIVO.
    # ───────────────────────────────────────────────────────────
    exito_plt, resultado_plt = Plantilla.obtener_activa_por_id(plantilla_id)

    # ───────────────────────────────────────────────────────────
    # Elemento:           if not exito_plt:
    # Comentario técnico: Verifica si la plantilla no existe, está inactiva o falló la consulta en SQLite.
    # Función técnica:    Bloquea la apertura de compra cuando el producto no está disponible.
    # Rol arquitectónico: Control de disponibilidad del catálogo en la capa Controlador.
    # Diccionario:
    #   - not exito_plt: condición verdadera cuando el Modelo devuelve False.
    # ───────────────────────────────────────────────────────────
    if not exito_plt:
        # ───────────────────────────────────────────────────────────
        # Elemento:           mensaje = "La plantilla solicitada no está disponible." if resultado_plt == Plantilla.NO_EXISTE else "Ocurrió un error al consultar la plantilla. Intente nuevamente más tarde."
        # Comentario técnico: Selecciona el mensaje adecuado según si no existe/está inactiva o si ocurrió ERROR_BD.
        # Función técnica:    Evita mostrar detalles técnicos internos al usuario.
        # Rol arquitectónico: Traducción de código de control del Modelo a mensaje de usuario.
        # Diccionario:
        #   - Plantilla.NO_EXISTE: código que indica que la plantilla no existe o no está ACTIVO.
        # ───────────────────────────────────────────────────────────
        mensaje = "La plantilla solicitada no está disponible." if resultado_plt == Plantilla.NO_EXISTE else "Ocurrió un error al consultar la plantilla. Intente nuevamente más tarde."

        # ───────────────────────────────────────────────────────────
        # Elemento:           flash(mensaje, "error")
        # Comentario técnico: Registra el mensaje de error para mostrarlo tras la redirección.
        # Función técnica:    Comunica al usuario el motivo por el cual no se abrió la compra.
        # Rol arquitectónico: Notificación en la capa Controlador.
        # Diccionario:
        #   - flash: guarda el mensaje temporalmente hasta la siguiente respuesta HTML.
        # ───────────────────────────────────────────────────────────
        flash(mensaje, "error")

        # ───────────────────────────────────────────────────────────
        # Elemento:           return redirect(url_for('documento.inicio'))
        # Comentario técnico: Redirige a la página principal cuando la plantilla no está disponible.
        # Función técnica:    Mantiene al usuario en una ruta válida del sistema.
        # Rol arquitectónico: Salida controlada por indisponibilidad.
        # Diccionario:
        #   - redirect: ordena al navegador navegar hacia documento.inicio.
        # ───────────────────────────────────────────────────────────
        return redirect(url_for('documento.inicio'))

    # ───────────────────────────────────────────────────────────
    # Elemento:           exito_cmp, ya_comprada = Compra.ya_fue_comprada(usuario_id, plantilla_id)
    # Comentario técnico: Consulta al Modelo Compra si el usuario autenticado ya compró esta plantilla.
    # Función técnica:    Aplica el paso 8 del primer diagrama de secuencia de CU-07.
    # Rol arquitectónico: Validación de no recompra en la capa Controlador.
    # Diccionario:
    #   - ya_fue_comprada: método de Compra que verifica si existe registro para (usuario_id, plantilla_id).
    # ───────────────────────────────────────────────────────────
    exito_cmp, ya_comprada = Compra.ya_fue_comprada(usuario_id, plantilla_id)

    # ───────────────────────────────────────────────────────────
    # Elemento:           if not exito_cmp:
    # Comentario técnico: Comprueba si ocurrió un error técnico en la base de datos al consultar compras previas.
    # Función técnica:    Impide continuar hacia la simulación si no se pudo verificar la no duplicidad.
    # Rol arquitectónico: Manejo de fallo técnico en la capa Controlador.
    # Diccionario:
    #   - not exito_cmp: indica que Compra.ya_fue_comprada devolvió (False, ERROR_BD).
    # ───────────────────────────────────────────────────────────
    if not exito_cmp:
        # ───────────────────────────────────────────────────────────
        # Elemento:           flash("No se pudo verificar el estado de compra. Intente nuevamente más tarde.", "error")
        # Comentario técnico: Muestra un mensaje genérico de error ante un fallo de base de datos.
        # Función técnica:    Evita exponer excepciones técnicas de SQLite al usuario.
        # Rol arquitectónico: Notificación controlada de error.
        # Diccionario:
        #   - error: categoría del mensaje flash de alerta.
        # ───────────────────────────────────────────────────────────
        flash("No se pudo verificar el estado de compra. Intente nuevamente más tarde.", "error")

        # ───────────────────────────────────────────────────────────
        # Elemento:           return redirect(url_for('documento.ver_documento', id_texto=str(plantilla_id)))
        # Comentario técnico: Redirige de vuelta a la página del documento.
        # Función técnica:    Retorna al detalle de la plantilla de forma segura.
        # Rol arquitectónico: Salida de error hacia la ruta pública del documento.
        # Diccionario:
        #   - ver_documento: función de vista que muestra el detalle público de la plantilla.
        # ───────────────────────────────────────────────────────────
        return redirect(url_for('documento.ver_documento', id_texto=str(plantilla_id)))

    # ───────────────────────────────────────────────────────────
    # Elemento:           if ya_comprada:
    # Comentario técnico: Evalúa si el usuario ya había comprado previamente la plantilla seleccionada.
    # Función técnica:    Aplica el paso 10 del primer diagrama de secuencia para impedir una nueva compra.
    # Rol arquitectónico: Bloqueo de recompra en la capa Controlador (CU-07).
    # Diccionario:
    #   - ya_comprada: booleano True cuando ya existe una compra previa del usuario para esa plantilla.
    # ───────────────────────────────────────────────────────────
    if ya_comprada:
        # ───────────────────────────────────────────────────────────
        # Elemento:           plantilla_vista = _preparar_plantilla_vista(resultado_plt)
        # Comentario técnico: Prepara los datos públicos formateados de la plantilla para mostrar la vista bloqueada.
        # Función técnica:    Impide nuevas simulaciones y habilita el botón Descargar en compra.html.
        # Rol arquitectónico: Control de recompra en GET de la capa Controlador (CU-07).
        # Diccionario:
        #   - _preparar_plantilla_vista: función auxiliar que formatea precio_texto y portada_existe.
        # ───────────────────────────────────────────────────────────
        plantilla_vista = _preparar_plantilla_vista(resultado_plt)

        # ───────────────────────────────────────────────────────────
        # Elemento:           respuesta = make_response(render_template('compra.html', plantilla=plantilla_vista, compra_exitosa=True, ya_comprada=True, opcion_seleccionada=None, estado_alerta="info", mensaje_alerta="Esta plantilla ya fue comprada. Puede descargar su documento o ir al panel del cliente."))
        # Comentario técnico: Renderiza compra.html con descarga habilitada y simulaciones bloqueadas.
        # Función técnica:    Evita ejecutar una nueva simulación cuando el usuario ya adquirió la plantilla.
        # Rol arquitectónico: Respuesta de bloqueo de recompra en la capa Controlador.
        # Diccionario:
        #   - ya_comprada=True: indica a la Vista que debe mantener bloqueadas las opciones de simulación.
        # ───────────────────────────────────────────────────────────
        respuesta = make_response(render_template('compra.html', plantilla=plantilla_vista, compra_exitosa=True, ya_comprada=True, opcion_seleccionada=None, estado_alerta="info", mensaje_alerta="Esta plantilla ya fue comprada. Puede descargar su documento o ir al panel del cliente."))

        # ───────────────────────────────────────────────────────────
        # Elemento:           return _sin_cache(respuesta)
        # Comentario técnico: Devuelve la respuesta protegida con cabeceras anti-caché.
        # Función técnica:    Impide el almacenamiento en caché de la vista autenticada.
        # Rol arquitectónico: Salida protegida en la capa Controlador.
        # Diccionario:
        #   - _sin_cache: aplica Cache-Control, Pragma y Expires.
        # ───────────────────────────────────────────────────────────
        return _sin_cache(respuesta)

    # ───────────────────────────────────────────────────────────
    # Elemento:           plantilla_vista = _preparar_plantilla_vista(resultado_plt)
    # Comentario técnico: Formatea precio_texto y verifica portada_existe para la vista de simulación.
    # Función técnica:    Entrega a compra.html los datos públicos listos para renderizar.
    # Rol arquitectónico: Preparación de contexto de Vista en la capa Controlador.
    # Diccionario:
    #   - plantilla_vista: diccionario con los datos públicos formateados de la plantilla.
    # ───────────────────────────────────────────────────────────
    plantilla_vista = _preparar_plantilla_vista(resultado_plt)

    # ───────────────────────────────────────────────────────────
    # Elemento:           respuesta = make_response(render_template('compra.html', plantilla=plantilla_vista, compra_exitosa=False, ya_comprada=False, opcion_seleccionada=None, estado_alerta=None, mensaje_alerta=None))
    # Comentario técnico: Renderiza la vista de simulación de compra con las tres opciones habilitadas.
    # Función técnica:    Construye la respuesta HTML inicial para que el usuario seleccione una opción de simulación.
    # Rol arquitectónico: Coordinación de la capa Vista desde la capa Controlador (CU-07).
    # Diccionario:
    #   - render_template: función de Flask que combina compra.html con el contexto.
    # ───────────────────────────────────────────────────────────
    respuesta = make_response(render_template('compra.html', plantilla=plantilla_vista, compra_exitosa=False, ya_comprada=False, opcion_seleccionada=None, estado_alerta=None, mensaje_alerta=None))

    # ───────────────────────────────────────────────────────────
    # Elemento:           return _sin_cache(respuesta)
    # Comentario técnico: Aplica cabeceras anti-caché a la página de compra antes de devolverla.
    # Función técnica:    Evita que el navegador almacene en caché la pantalla autenticada de simulación.
    # Rol arquitectónico: Respuesta final protegida del flujo GET de compra.
    # Diccionario:
    #   - _sin_cache: función local que agrega Cache-Control, Pragma y Expires a la respuesta.
    # ───────────────────────────────────────────────────────────
    return _sin_cache(respuesta)


# ───────────────────────────────────────────────────────────
# Elemento:           @compra_bp.route('/comprar-documento/<id_texto>', methods=['POST'])
# Comentario técnico: Asocia la ruta POST /comprar/<id_texto> con el procesamiento de la simulación de pago.
# Función técnica:    Atiende el envío del formulario de simulación siguiendo el segundo diagrama de secuencia de CU-07.
# Rol arquitectónico: Punto de entrada HTTP POST de compra en la capa Controlador.
# Diccionario:
#   - POST: método HTTP utilizado para enviar datos de formulario y ejecutar acciones de registro.
# ───────────────────────────────────────────────────────────
@compra_bp.route('/comprar-documento/<id_texto>', methods=['POST'])
# ───────────────────────────────────────────────────────────
# Elemento:           def procesar_simulacion_pago(id_texto):
# Comentario técnico: Procesa únicamente las tres opciones de simulación (exito, no_aprobado, excepcion) sin pasarelas reales.
# Función técnica:    Registra la compra en el Modelo solo cuando la opción es exito y habilita la descarga únicamente si el Modelo confirma.
# Rol arquitectónico: Controlador del flujo «Procesar simulación de pago (POST)» de CU-07.
# Diccionario:
#   - procesar_simulacion_pago: función que coordina los tres caminos del segundo diagrama de secuencia.
# ───────────────────────────────────────────────────────────
def procesar_simulacion_pago(id_texto):
    # ───────────────────────────────────────────────────────────
    # Elemento:           redireccion = requiere_sesion()
    # Comentario técnico: Verifica la sesión autenticada al inicio de la solicitud POST.
    # Función técnica:    Impide procesar pagos simulados sin usuario autenticado.
    # Rol arquitectónico: Primera barrera de seguridad obligatoria en la capa Controlador.
    # Diccionario:
    #   - requiere_sesion: función de apoyo que valida session['cliente_id'].
    # ───────────────────────────────────────────────────────────
    redireccion = requiere_sesion()

    # ───────────────────────────────────────────────────────────
    # Elemento:           if redireccion:
    # Comentario técnico: Comprueba si requiere_sesion() ordenó redirigir al ingreso.
    # Función técnica:    Detiene la petición antes de leer el formulario o consultar la base de datos.
    # Rol arquitectónico: Salida temprana por falta de autenticación.
    # Diccionario:
    #   - redireccion: objeto de redirección devuelto cuando no hay sesión activa.
    # ───────────────────────────────────────────────────────────
    if redireccion:
        # ───────────────────────────────────────────────────────────
        # Elemento:           return redireccion
        # Comentario técnico: Redirige al usuario no autenticado hacia /ingreso.
        # Función técnica:    Bloquea el procesamiento POST anónimo.
        # Rol arquitectónico: Respuesta de seguridad de la ruta.
        # Diccionario:
        #   - return: finaliza la función devolviendo la redirección.
        # ───────────────────────────────────────────────────────────
        return redireccion

    # ───────────────────────────────────────────────────────────
    # Elemento:           usuario_id = session.get('cliente_id')
    # Comentario técnico: Obtiene el identificador del usuario autenticado desde la sesión.
    # Función técnica:    Identifica al comprador que solicita registrar la compra.
    # Rol arquitectónico: Lectura de identidad autenticada en la capa Controlador.
    # Diccionario:
    #   - session.get('cliente_id'): lectura segura del id de usuario almacenado en la sesión.
    # ───────────────────────────────────────────────────────────
    usuario_id = session.get('cliente_id')

    # ───────────────────────────────────────────────────────────
    # Elemento:           plantilla_id = _convertir_id(id_texto)
    # Comentario técnico: Valida y convierte el identificador recibido en la URL.
    # Función técnica:    Asegura que plantilla_id sea un entero positivo antes de consultar el Modelo.
    # Rol arquitectónico: Validación de entrada HTTP en la capa Controlador.
    # Diccionario:
    #   - plantilla_id: identificador entero positivo de la plantilla o None si es inválido.
    # ───────────────────────────────────────────────────────────
    plantilla_id = _convertir_id(id_texto)

    # ───────────────────────────────────────────────────────────
    # Elemento:           if plantilla_id is None:
    # Comentario técnico: Verifica si el identificador de la URL no es válido.
    # Función técnica:    Redirige al inicio si la URL fue manipulada con un id no numérico.
    # Rol arquitectónico: Protección ante entradas inválidas.
    # Diccionario:
    #   - is None: comprueba que el resultado de _convertir_id sea nulo.
    # ───────────────────────────────────────────────────────────
    if plantilla_id is None:
        # ───────────────────────────────────────────────────────────
        # Elemento:           flash("El identificador de la plantilla no es válido.", "error")
        # Comentario técnico: Registra el mensaje flash de identificador inválido.
        # Función técnica:    Informa al usuario del error de entrada.
        # Rol arquitectónico: Retroalimentación al usuario desde el Controlador.
        # Diccionario:
        #   - flash: almacena un aviso temporal para la siguiente vista.
        # ───────────────────────────────────────────────────────────
        flash("El identificador de la plantilla no es válido.", "error")

        # ───────────────────────────────────────────────────────────
        # Elemento:           return redirect(url_for('documento.inicio'))
        # Comentario técnico: Redirige a la página principal del catálogo.
        # Función técnica:    Evita continuar con un identificador inválido.
        # Rol arquitectónico: Salida controlada hacia documento.inicio.
        # Diccionario:
        #   - redirect: ordena navegar a la ruta principal.
        # ───────────────────────────────────────────────────────────
        return redirect(url_for('documento.inicio'))

    # ───────────────────────────────────────────────────────────
    # Elemento:           exito_plt, resultado_plt = Plantilla.obtener_activa_por_id(plantilla_id)
    # Comentario técnico: Consulta al Modelo Plantilla los datos de la plantilla activa y su precio real.
    # Función técnica:    Garantiza que el precio enviado a Compra.registrar provenga del Modelo y no sea alterado por el cliente.
    # Rol arquitectónico: Paso 5 del segundo diagrama de secuencia (consulta de plantilla en el Controlador).
    # Diccionario:
    #   - resultado_plt: diccionario con los datos públicos de la plantilla activa, incluido precio.
    # ───────────────────────────────────────────────────────────
    exito_plt, resultado_plt = Plantilla.obtener_activa_por_id(plantilla_id)

    # ───────────────────────────────────────────────────────────
    # Elemento:           if not exito_plt:
    # Comentario técnico: Verifica si la plantilla no existe, no está ACTIVO o ocurrió un error de base de datos.
    # Función técnica:    Impide procesar cualquier simulación sobre una plantilla no disponible.
    # Rol arquitectónico: Validación de disponibilidad del producto en la capa Controlador.
    # Diccionario:
    #   - not exito_plt: verdadero cuando obtener_activa_por_id devuelve False.
    # ───────────────────────────────────────────────────────────
    if not exito_plt:
        # ───────────────────────────────────────────────────────────
        # Elemento:           mensaje = "La plantilla solicitada no está disponible." if resultado_plt == Plantilla.NO_EXISTE else "Ocurrió un error al consultar la plantilla. Intente nuevamente más tarde."
        # Comentario técnico: Determina el mensaje adecuado según el código devuelto por Plantilla.
        # Función técnica:    Diferencia entre producto inexistente/inactivo y error técnico de SQLite.
        # Rol arquitectónico: Traducción de respuesta del Modelo en la capa Controlador.
        # Diccionario:
        #   - Plantilla.NO_EXISTE: constante que indica ausencia de plantilla activa.
        # ───────────────────────────────────────────────────────────
        mensaje = "La plantilla solicitada no está disponible." if resultado_plt == Plantilla.NO_EXISTE else "Ocurrió un error al consultar la plantilla. Intente nuevamente más tarde."

        # ───────────────────────────────────────────────────────────
        # Elemento:           flash(mensaje, "error")
        # Comentario técnico: Guarda el mensaje de error en flash.
        # Función técnica:    Prepara el aviso para la pantalla destino.
        # Rol arquitectónico: Notificación al usuario desde el Controlador.
        # Diccionario:
        #   - flash: cola temporal de mensajes en Flask.
        # ───────────────────────────────────────────────────────────
        flash(mensaje, "error")

        # ───────────────────────────────────────────────────────────
        # Elemento:           return redirect(url_for('documento.inicio'))
        # Comentario técnico: Redirige a la página principal al no estar disponible la plantilla.
        # Función técnica:    Finaliza el flujo POST de forma segura.
        # Rol arquitectónico: Salida controlada hacia el catálogo.
        # Diccionario:
        #   - documento.inicio: endpoint de la página principal.
        # ───────────────────────────────────────────────────────────
        return redirect(url_for('documento.inicio'))

    # ───────────────────────────────────────────────────────────
    # Elemento:           opcion = request.form.get('opcion_simulacion', '').strip().lower()
    # Comentario técnico: Lee la opción de simulación enviada en el formulario POST y la normaliza.
    # Función técnica:    Obtiene el valor seleccionado entre exito, no_aprobado o excepcion.
    # Rol arquitectónico: Captura de entrada de formulario en la capa Controlador.
    # Diccionario:
    #   - request.form: diccionario de Flask con los campos enviados mediante POST.
    # ───────────────────────────────────────────────────────────
    opcion = request.form.get('opcion_simulacion', '').strip().lower()

    # ───────────────────────────────────────────────────────────
    # Elemento:           opciones_simulacion = ("exito", "no_aprobado", "excepcion")
    # Comentario técnico: Mantiene disponibles las tres opciones de simulación para re-renderizar la vista si es necesario.
    # Función técnica:    Permite permanecer en la página de simulación cuando el pago no es aprobado o ocurre excepción.
    # Rol arquitectónico: Dato de contexto para la Vista en la capa Controlador.
    # Diccionario:
    #   - opciones_simulacion: tupla con las tres opciones válidas de simulación de pago.
    # ───────────────────────────────────────────────────────────
    opciones_simulacion = ("exito", "no_aprobado", "excepcion")

    # ───────────────────────────────────────────────────────────
    # Elemento:           if opcion == "exito":
    # Comentario técnico: Evalúa el Camino 1 del segundo diagrama de secuencia (simulación exitosa).
    # Función técnica:    Solicita el registro de la compra al Modelo Compra antes de habilitar la descarga.
    # Rol arquitectónico: Rama de éxito simulado en la capa Controlador.
    # Diccionario:
    #   - exito: opción de simulación que representa un pago aprobado.
    # ───────────────────────────────────────────────────────────
    if opcion == "exito":
        # ───────────────────────────────────────────────────────────
        # Elemento:           precio_pagado = resultado_plt["precio"]
        # Comentario técnico: Toma el precio oficial de la plantilla desde el resultado del Modelo Plantilla.
        # Función técnica:    Evita confiar en precios manipulables desde el cliente y conserva el valor exacto.
        # Rol arquitectónico: Protección de integridad de precio en la capa Controlador.
        # Diccionario:
        #   - precio_pagado: valor monetario de la plantilla que se enviará a Compra.registrar.
        # ───────────────────────────────────────────────────────────
        precio_pagado = resultado_plt["precio"]

        # ───────────────────────────────────────────────────────────
        # Elemento:           exito_reg, codigo_reg = Compra.registrar(usuario_id, plantilla_id, precio_pagado)
        # Comentario técnico: Invoca al Modelo Compra para validar reglas de negocio y persistir la compra en SQLite.
        # Función técnica:    Ejecuta el flujo transaccional completo en logic/compra.py.
        # Rol arquitectónico: Delegación de persistencia al Modelo Compra (MVC).
        # Diccionario:
        #   - Compra.registrar: método del Modelo que valida existencia, estado ACTIVO, no duplicidad e inserta en compras.
        # ───────────────────────────────────────────────────────────
        exito_reg, codigo_reg = Compra.registrar(usuario_id, plantilla_id, precio_pagado)

        # ───────────────────────────────────────────────────────────
        # Elemento:           if exito_reg:
        # Comentario técnico: Comprueba si el Modelo confirmó el registro exitoso de la compra.
        # Función técnica:    Solo habilita la opción de descarga cuando exito_reg es True.
        # Rol arquitectónico: Validación estricta de confirmación del Modelo en la capa Controlador.
        # Diccionario:
        #   - exito_reg: booleano devuelto por Compra.registrar; True únicamente tras COMMIT exitoso.
        # ───────────────────────────────────────────────────────────
        if exito_reg:
            # ───────────────────────────────────────────────────────────
            # Elemento:           flash("Compra registrada exitosamente. Ya puede descargar su documento.", "exito")
            # Comentario técnico: Envía el mensaje de confirmación de compra exitosa.
            # Función técnica:    Informa al usuario que el documento quedó listo para descarga.
            # Rol arquitectónico: Retroalimentación positiva en la capa Controlador.
            # Diccionario:
            #   - exito: categoría flash de confirmación.
            # ───────────────────────────────────────────────────────────
            flash("Compra registrada exitosamente. Ya puede descargar su documento.", "exito")

            # ───────────────────────────────────────────────────────────
            # Elemento:           respuesta = make_response(render_template('compra.html', plantilla=resultado_plt, opciones_simulacion=opciones_simulacion, compra_exitosa=True))
            # Comentario técnico: Renderiza la vista de compra con compra_exitosa=True para habilitar el botón «Descargar».
            # Función técnica:    Permite a la Vista mostrar la confirmación y la opción de descarga sin exponer archivos físicos.
            # Rol arquitectónico: Respuesta de éxito del segundo diagrama de secuencia en la capa Controlador.
            # Diccionario:
            #   - compra_exitosa: bandera booleana que habilita la opción «Descargar» en la vista.
            # ───────────────────────────────────────────────────────────
            respuesta = make_response(render_template('compra.html', plantilla=resultado_plt, opciones_simulacion=opciones_simulacion, compra_exitosa=True))

            # ───────────────────────────────────────────────────────────
            # Elemento:           return _sin_cache(respuesta)
            # Comentario técnico: Devuelve la respuesta con cabeceras anti-caché.
            # Función técnica:    Evita que el navegador almacene la confirmación autenticada en caché.
            # Rol arquitectónico: Salida protegida de compra exitosa.
            # Diccionario:
            #   - _sin_cache: función auxiliar que desactiva el almacenamiento en caché.
            # ───────────────────────────────────────────────────────────
            return _sin_cache(respuesta)

        # ───────────────────────────────────────────────────────────
        # Elemento:           if codigo_reg == Compra.DUPLICADA:
        # Comentario técnico: Evalúa si el Modelo rechazó la compra por existir un registro previo del mismo usuario.
        # Función técnica:    Impide duplicar la compra y dirige al comportamiento de panel del cliente.
        # Rol arquitectónico: Manejo de código de control DUPLICADA en la capa Controlador.
        # Diccionario:
        #   - Compra.DUPLICADA: código devuelto por el Modelo cuando ya existe compra previa.
        # ───────────────────────────────────────────────────────────
        if codigo_reg == Compra.DUPLICADA:
            # ───────────────────────────────────────────────────────────
            # Elemento:           flash("Esta plantilla ya fue comprada. Puede acceder desde el panel del cliente.", "info")
            # Comentario técnico: Informa al usuario que ya adquirió esa plantilla anteriormente.
            # Función técnica:    Mantiene coherencia con la regla de no duplicidad de CU-07.
            # Rol arquitectónico: Notificación de regla de negocio en el Controlador.
            # Diccionario:
            #   - flash: almacena el aviso informativo para la siguiente pantalla.
            # ───────────────────────────────────────────────────────────
            flash("Esta plantilla ya fue comprada. Puede acceder desde el panel del cliente.", "info")

            # ───────────────────────────────────────────────────────────
            # Elemento:           return redirect(url_for('documento.ver_documento', id_texto=str(plantilla_id)))
            # Comentario técnico: Redirige a la página del documento donde se muestra el acceso al panel del cliente.
            # Función técnica:    Evita permanecer en el formulario de compra ante un intento duplicado.
            # Rol arquitectónico: Salida controlada ante compra duplicada.
            # Diccionario:
            #   - redirect: redirección HTTP hacia documento.ver_documento.
            # ───────────────────────────────────────────────────────────
            return redirect(url_for('documento.ver_documento', id_texto=str(plantilla_id)))

        # ───────────────────────────────────────────────────────────
        # Elemento:           if codigo_reg == Compra.NO_EXISTE or codigo_reg is None:
        # Comentario técnico: Evalúa si la plantilla dejó de existir o dejó de estar ACTIVA antes de registrar.
        # Función técnica:    Informa que la plantilla no está disponible y redirige al inicio.
        # Rol arquitectónico: Manejo de códigos de rechazo de disponibilidad en la capa Controlador.
        # Diccionario:
        #   - Compra.NO_EXISTE: código cuando la plantilla no existe en la base de datos.
        # ───────────────────────────────────────────────────────────
        if codigo_reg == Compra.NO_EXISTE or codigo_reg is None:
            # ───────────────────────────────────────────────────────────
            # Elemento:           flash("La plantilla solicitada no está disponible.", "error")
            # Comentario técnico: Informa al usuario que el documento ya no se encuentra disponible.
            # Función técnica:    Notifica el rechazo sin exponer detalles internos.
            # Rol arquitectónico: Notificación de indisponibilidad en el Controlador.
            # Diccionario:
            #   - error: categoría del aviso flash.
            # ───────────────────────────────────────────────────────────
            flash("La plantilla solicitada no está disponible.", "error")

            # ───────────────────────────────────────────────────────────
            # Elemento:           return redirect(url_for('documento.inicio'))
            # Comentario técnico: Redirige al catálogo principal.
            # Función técnica:    Retorna al usuario a una ruta pública segura.
            # Rol arquitectónico: Salida controlada por indisponibilidad.
            # Diccionario:
            #   - documento.inicio: ruta raíz del catálogo público.
            # ───────────────────────────────────────────────────────────
            return redirect(url_for('documento.inicio'))

        # ───────────────────────────────────────────────────────────
        # Elemento:           flash("Ocurrió un error en la base de datos al registrar la compra. Intente nuevamente más tarde.", "error")
        # Comentario técnico: Maneja el caso ERROR_BD devuelto por Compra.registrar tras ejecutar ROLLBACK.
        # Función técnica:    Informa el fallo técnico de forma genérica sin habilitar la descarga.
        # Rol arquitectónico: Manejo controlado de ERROR_BD en la capa Controlador.
        # Diccionario:
        #   - ERROR_BD: código que indica una falla técnica en SQLite.
        # ───────────────────────────────────────────────────────────
        flash("Ocurrió un error en la base de datos al registrar la compra. Intente nuevamente más tarde.", "error")

        # ───────────────────────────────────────────────────────────
        # Elemento:           respuesta = make_response(render_template('compra.html', plantilla=resultado_plt, opciones_simulacion=opciones_simulacion, compra_exitosa=False))
        # Comentario técnico: Permanece en la página de simulación con compra_exitosa=False.
        # Función técnica:    No habilita descarga cuando el Modelo no confirmó el registro.
        # Rol arquitectónico: Respuesta segura ante error de persistencia.
        # Diccionario:
        #   - compra_exitosa=False: mantiene deshabilitada la opción de descarga.
        # ───────────────────────────────────────────────────────────
        respuesta = make_response(render_template('compra.html', plantilla=resultado_plt, opciones_simulacion=opciones_simulacion, compra_exitosa=False))

        # ───────────────────────────────────────────────────────────
        # Elemento:           return _sin_cache(respuesta)
        # Comentario técnico: Devuelve la respuesta con cabeceras anti-caché.
        # Función técnica:    Protege la vista autenticada de simulación.
        # Rol arquitectónico: Salida protegida ante error de base de datos.
        # Diccionario:
        #   - _sin_cache: aplica Cache-Control, Pragma y Expires.
        # ───────────────────────────────────────────────────────────
        return _sin_cache(respuesta)

    # ───────────────────────────────────────────────────────────
    # Elemento:           if opcion == "no_aprobado":
    # Comentario técnico: Evalúa el Camino 2 del segundo diagrama de secuencia (pago no aprobado).
    # Función técnica:    No llama a Compra.registrar y mantiene al usuario en la página de simulación para reintentar.
    # Rol arquitectónico: Rama de pago no aprobado en la capa Controlador.
    # Diccionario:
    #   - no_aprobado: opción de simulación que representa un rechazo del pago.
    # ───────────────────────────────────────────────────────────
    if opcion == "no_aprobado":
        # ───────────────────────────────────────────────────────────
        # Elemento:           flash("El pago no fue aprobado. Puede intentar nuevamente.", "error")
        # Comentario técnico: Muestra el mensaje correspondiente al pago no aprobado.
        # Función técnica:    Informa al usuario que la transacción simulada fue rechazada.
        # Rol arquitectónico: Retroalimentación del Camino 2 en la capa Controlador.
        # Diccionario:
        #   - flash: envía el mensaje de rechazo a la vista de simulación.
        # ───────────────────────────────────────────────────────────
        flash("El pago no fue aprobado. Puede intentar nuevamente.", "error")

        # ───────────────────────────────────────────────────────────
        # Elemento:           respuesta = make_response(render_template('compra.html', plantilla=resultado_plt, opciones_simulacion=opciones_simulacion, compra_exitosa=False))
        # Comentario técnico: Renderiza la página de simulación sin habilitar la descarga.
        # Función técnica:    Permite al usuario permanecer en la página para reintentar.
        # Rol arquitectónico: Respuesta del Camino 2 del segundo diagrama de secuencia.
        # Diccionario:
        #   - compra_exitosa=False: impide mostrar el botón de descarga.
        # ───────────────────────────────────────────────────────────
        respuesta = make_response(render_template('compra.html', plantilla=resultado_plt, opciones_simulacion=opciones_simulacion, compra_exitosa=False))

        # ───────────────────────────────────────────────────────────
        # Elemento:           return _sin_cache(respuesta)
        # Comentario técnico: Devuelve la vista protegida con cabeceras anti-caché.
        # Función técnica:    Evita almacenamiento temporal en el navegador.
        # Rol arquitectónico: Salida protegida del Camino 2.
        # Diccionario:
        #   - _sin_cache: función auxiliar anti-caché.
        # ───────────────────────────────────────────────────────────
        return _sin_cache(respuesta)

    # ───────────────────────────────────────────────────────────
    # Elemento:           if opcion == "excepcion":
    # Comentario técnico: Evalúa el Camino 3 del segundo diagrama de secuencia (excepción del sistema).
    # Función técnica:    No llama a Compra.registrar, no habilita descarga y muestra el mensaje de excepción.
    # Rol arquitectónico: Rama de excepción simulada en la capa Controlador.
    # Diccionario:
    #   - excepcion: opción de simulación que representa una falla del sistema durante el pago.
    # ───────────────────────────────────────────────────────────
    if opcion == "excepcion":
        # ───────────────────────────────────────────────────────────
        # Elemento:           flash("Ocurrió una excepción del sistema durante la simulación de pago. Intente nuevamente.", "error")
        # Comentario técnico: Muestra el mensaje correspondiente a una excepción ocurrida en la simulación.
        # Función técnica:    Informa al usuario sin registrar compra ni habilitar descarga.
        # Rol arquitectónico: Retroalimentación del Camino 3 en la capa Controlador.
        # Diccionario:
        #   - flash: almacena el aviso de excepción para la vista.
        # ───────────────────────────────────────────────────────────
        flash("Ocurrió una excepción del sistema durante la simulación de pago. Intente nuevamente.", "error")

        # ───────────────────────────────────────────────────────────
        # Elemento:           respuesta = make_response(render_template('compra.html', plantilla=resultado_plt, opciones_simulacion=opciones_simulacion, compra_exitosa=False))
        # Comentario técnico: Permanece en la página de simulación con compra_exitosa=False.
        # Función técnica:    Permite reintentar sin haber registrado ninguna compra.
        # Rol arquitectónico: Respuesta del Camino 3 del segundo diagrama de secuencia.
        # Diccionario:
        #   - render_template: vuelve a mostrar compra.html con los datos de la plantilla.
        # ───────────────────────────────────────────────────────────
        respuesta = make_response(render_template('compra.html', plantilla=resultado_plt, opciones_simulacion=opciones_simulacion, compra_exitosa=False))

        # ───────────────────────────────────────────────────────────
        # Elemento:           return _sin_cache(respuesta)
        # Comentario técnico: Devuelve la respuesta con cabeceras anti-caché.
        # Función técnica:    Protege la vista de simulación contra almacenamiento en caché.
        # Rol arquitectónico: Salida protegida del Camino 3.
        # Diccionario:
        #   - _sin_cache: aplica cabeceras anti-caché.
        # ───────────────────────────────────────────────────────────
        return _sin_cache(respuesta)

    # ───────────────────────────────────────────────────────────
    # Elemento:           flash("Debe seleccionar una opción de simulación válida.", "error")
    # Comentario técnico: Maneja cualquier valor distinto a las tres opciones de simulación definidas.
    # Función técnica:    Rechaza opciones no contempladas sin registrar compra ni habilitar descarga.
    # Rol arquitectónico: Validación defensiva de entrada de formulario en la capa Controlador.
    # Diccionario:
    #   - validación defensiva: comprobación que protege la ruta ante valores inesperados enviados por POST.
    # ───────────────────────────────────────────────────────────
    flash("Debe seleccionar una opción de simulación válida.", "error")

    # ───────────────────────────────────────────────────────────
    # Elemento:           respuesta = make_response(render_template('compra.html', plantilla=resultado_plt, opciones_simulacion=opciones_simulacion, compra_exitosa=False))
    # Comentario técnico: Vuelve a mostrar la página de simulación sin habilitar descarga.
    # Función técnica:    Mantiene al usuario en la página de compra para elegir una opción válida.
    # Rol arquitectónico: Respuesta de respaldo ante opción inválida.
    # Diccionario:
    #   - compra_exitosa=False: mantiene deshabilitada la descarga.
    # ───────────────────────────────────────────────────────────
    respuesta = make_response(render_template('compra.html', plantilla=resultado_plt, opciones_simulacion=opciones_simulacion, compra_exitosa=False))

    # ───────────────────────────────────────────────────────────
    # Elemento:           return _sin_cache(respuesta)
    # Comentario técnico: Devuelve la respuesta con cabeceras anti-caché.
    # Función técnica:    Cierra de forma segura el flujo POST ante opción inválida.
    # Rol arquitectónico: Salida protegida de la ruta POST.
    # Diccionario:
    #   - _sin_cache: aplica Cache-Control, Pragma y Expires.
    # ───────────────────────────────────────────────────────────
    return _sin_cache(respuesta)


# ───────────────────────────────────────────────────────────
# Elemento:           @compra_bp.route('/descargar/<id_texto>', methods=['GET'])
# Comentario técnico: Asocia la ruta GET /descargar/<id_texto> con la descarga autorizada del documento Word.
# Función técnica:    Atiende la solicitud de descarga verificando sesión y propiedad de la compra antes de acceder a RUTA_WORD_PRIVADA.
# Rol arquitectónico: Punto de entrada HTTP GET de descarga segura en la capa Controlador (CU-07).
# Diccionario:
#   - GET: método HTTP utilizado para solicitar la descarga del documento adquirido.
# ───────────────────────────────────────────────────────────
@compra_bp.route('/descargar/<id_texto>', methods=['GET'])
# ───────────────────────────────────────────────────────────
# Elemento:           def descargar_documento(id_texto):
# Comentario técnico: Verifica autenticación, propiedad de la compra, existencia del archivo privado y envía el documento con cabeceras anti-caché.
# Función técnica:    Impide que usuarios sin compra válida descarguen archivos manipulando la URL y no expone rutas internas.
# Rol arquitectónico: Controlador de descarga autorizada de CU-07 en la capa Controlador.
# Diccionario:
#   - descargar_documento: función que coordina la autorización y entrega segura del archivo .docx.
# ───────────────────────────────────────────────────────────
def descargar_documento(id_texto):
    # ───────────────────────────────────────────────────────────
    # Elemento:           redireccion = requiere_sesion()
    # Comentario técnico: Ejecuta requiere_sesion() al inicio de la solicitud antes de leer datos o archivos.
    # Función técnica:    Garantiza que ningún visitante anónimo pueda intentar descargar documentos.
    # Rol arquitectónico: Primera barrera de seguridad obligatoria de la ruta de descarga.
    # Diccionario:
    #   - requiere_sesion: función que valida la existencia de cliente_id en session.
    # ───────────────────────────────────────────────────────────
    redireccion = requiere_sesion()

    # ───────────────────────────────────────────────────────────
    # Elemento:           if redireccion:
    # Comentario técnico: Comprueba si el usuario carece de sesión activa.
    # Función técnica:    Detiene la ejecución antes de consultar modelos o acceder al sistema de archivos.
    # Rol arquitectónico: Salida temprana por falta de autenticación.
    # Diccionario:
    #   - redireccion: redirección hacia /ingreso cuando no hay sesión.
    # ───────────────────────────────────────────────────────────
    if redireccion:
        # ───────────────────────────────────────────────────────────
        # Elemento:           return redireccion
        # Comentario técnico: Redirige al usuario no autenticado a /ingreso.
        # Función técnica:    Bloquea la descarga sin sesión.
        # Rol arquitectónico: Respuesta de seguridad de acceso.
        # Diccionario:
        #   - return: finaliza la función entregando la redirección.
        # ───────────────────────────────────────────────────────────
        return redireccion

    # ───────────────────────────────────────────────────────────
    # Elemento:           usuario_id = session.get('cliente_id')
    # Comentario técnico: Obtiene el identificador del usuario autenticado desde session['cliente_id'].
    # Función técnica:    Identifica al usuario para comprobar si es el comprador real de la plantilla.
    # Rol arquitectónico: Identificación del solicitante en la capa Controlador.
    # Diccionario:
    #   - session.get('cliente_id'): lee el id del usuario autenticado en Flask.
    # ───────────────────────────────────────────────────────────
    usuario_id = session.get('cliente_id')

    # ───────────────────────────────────────────────────────────
    # Elemento:           plantilla_id = _convertir_id(id_texto)
    # Comentario técnico: Convierte el identificador de texto recibido en la URL a entero positivo.
    # Función técnica:    Valida el formato del parámetro antes de consultar al Modelo Compra.
    # Rol arquitectónico: Validación de entrada HTTP en la capa Controlador.
    # Diccionario:
    #   - plantilla_id: identificador numérico de la plantilla solicitada para descarga.
    # ───────────────────────────────────────────────────────────
    plantilla_id = _convertir_id(id_texto)

    # ───────────────────────────────────────────────────────────
    # Elemento:           if plantilla_id is None:
    # Comentario técnico: Verifica si el identificador recibido en la URL es inválido.
    # Función técnica:    Redirige al inicio evitando consultas innecesarias con datos inválidos.
    # Rol arquitectónico: Protección de entrada en la capa Controlador.
    # Diccionario:
    #   - is None: comprueba si _convertir_id devolvió nulo.
    # ───────────────────────────────────────────────────────────
    if plantilla_id is None:
        # ───────────────────────────────────────────────────────────
        # Elemento:           flash("El identificador de la plantilla no es válido.", "error")
        # Comentario técnico: Envía un aviso de error por identificador inválido.
        # Función técnica:    Notifica al usuario sin exponer detalles técnicos.
        # Rol arquitectónico: Retroalimentación controlada al usuario.
        # Diccionario:
        #   - flash: almacena el mensaje temporal en Flask.
        # ───────────────────────────────────────────────────────────
        flash("El identificador de la plantilla no es válido.", "error")

        # ───────────────────────────────────────────────────────────
        # Elemento:           return redirect(url_for('documento.inicio'))
        # Comentario técnico: Redirige a la página principal del catálogo.
        # Función técnica:    Retorna a una ruta segura ante URL inválida.
        # Rol arquitectónico: Salida controlada hacia documento.inicio.
        # Diccionario:
        #   - redirect: ordena navegar a la ruta principal.
        # ───────────────────────────────────────────────────────────
        return redirect(url_for('documento.inicio'))

    # ───────────────────────────────────────────────────────────
    # Elemento:           exito_cmp, resultado_cmp = Compra.obtener_compra_para_descarga(usuario_id, plantilla_id)
    # Comentario técnico: Consulta al Modelo Compra si el usuario autenticado es el comprador de la plantilla solicitada.
    # Función técnica:    Verifica la propiedad de la compra antes de cualquier acceso al archivo físico.
    # Rol arquitectónico: Autorización de descarga delegada al Modelo Compra (MVC).
    # Diccionario:
    #   - obtener_compra_para_descarga: método de Compra que devuelve (True, dict) si el usuario compró la plantilla.
    # ───────────────────────────────────────────────────────────
    exito_cmp, resultado_cmp = Compra.obtener_compra_para_descarga(usuario_id, plantilla_id)

    # ───────────────────────────────────────────────────────────
    # Elemento:           if not exito_cmp:
    # Comentario técnico: Evalúa si el usuario no compró la plantilla (NO_EXISTE) o si falló la base de datos (ERROR_BD).
    # Función técnica:    Deniega la descarga impidiendo que otro usuario descargue manipulando la URL.
    # Rol arquitectónico: Barrera de autorización de propiedad en la capa Controlador.
    # Diccionario:
    #   - not exito_cmp: verdadero cuando no existe compra autorizada o hay error técnico.
    # ───────────────────────────────────────────────────────────
    if not exito_cmp:
        # ───────────────────────────────────────────────────────────
        # Elemento:           mensaje = "No tiene autorización para descargar este documento." if resultado_cmp == Compra.NO_EXISTE else "Ocurrió un error al verificar su compra. Intente nuevamente más tarde."
        # Comentario técnico: Selecciona el mensaje de rechazo según si falta autorización o hubo ERROR_BD.
        # Función técnica:    Informa el motivo sin revelar datos internos del sistema.
        # Rol arquitectónico: Traducción de código del Modelo a mensaje de usuario.
        # Diccionario:
        #   - Compra.NO_EXISTE: código que indica que el usuario no registra compra para esa plantilla.
        # ───────────────────────────────────────────────────────────
        mensaje = "No tiene autorización para descargar este documento." if resultado_cmp == Compra.NO_EXISTE else "Ocurrió un error al verificar su compra. Intente nuevamente más tarde."

        # ───────────────────────────────────────────────────────────
        # Elemento:           flash(mensaje, "error")
        # Comentario técnico: Registra el mensaje de denegación o error en flash.
        # Función técnica:    Muestra el aviso al usuario tras la redirección.
        # Rol arquitectónico: Notificación en la capa Controlador.
        # Diccionario:
        #   - flash: cola temporal de mensajes de Flask.
        # ───────────────────────────────────────────────────────────
        flash(mensaje, "error")

        # ───────────────────────────────────────────────────────────
        # Elemento:           return redirect(url_for('documento.ver_documento', id_texto=str(plantilla_id)))
        # Comentario técnico: Redirige a la página del documento sin entregar el archivo.
        # Función técnica:    Mantiene protegido el almacén privado ante accesos no autorizados.
        # Rol arquitectónico: Salida de denegación de descarga.
        # Diccionario:
        #   - ver_documento: ruta pública de detalle de la plantilla.
        # ───────────────────────────────────────────────────────────
        return redirect(url_for('documento.ver_documento', id_texto=str(plantilla_id)))

    # ───────────────────────────────────────────────────────────
    # Elemento:           plantilla = Plantilla()
    # Comentario técnico: Crea una instancia de Plantilla para cargar sus datos completos, incluido archivo_word.
    # Función técnica:    Prepara el objeto del Modelo necesario para invocar cargar_por_id.
    # Rol arquitectónico: Uso del Modelo Plantilla para localizar el archivo privado.
    # Diccionario:
    #   - Plantilla(): instancia vacía del Modelo Plantilla.
    # ───────────────────────────────────────────────────────────
    plantilla = Plantilla()

    # ───────────────────────────────────────────────────────────
    # Elemento:           exito_plt, codigo_plt = plantilla.cargar_por_id(plantilla_id)
    # Comentario técnico: Carga los atributos de la plantilla desde SQLite mediante cargar_por_id.
    # Función técnica:    Obtiene el nombre físico del archivo Word sin escribir SQL en el controlador.
    # Rol arquitectónico: Delegación de lectura de metadatos de archivo al Modelo Plantilla.
    # Diccionario:
    #   - cargar_por_id: método de Plantilla que llena sus atributos desde la base de datos.
    # ───────────────────────────────────────────────────────────
    exito_plt, codigo_plt = plantilla.cargar_por_id(plantilla_id)

    # ───────────────────────────────────────────────────────────
    # Elemento:           if not exito_plt or not plantilla.archivo_word:
    # Comentario técnico: Comprueba si falló la carga de la plantilla o si no tiene nombre de archivo Word asociado.
    # Función técnica:    Evita intentar leer un archivo inexistente en disco.
    # Rol arquitectónico: Validación previa al acceso al sistema de archivos en la capa Controlador.
    # Diccionario:
    #   - archivo_word: atributo de Plantilla con el nombre del archivo .docx guardado en RUTA_WORD_PRIVADA.
    # ───────────────────────────────────────────────────────────
    if not exito_plt or not plantilla.archivo_word:
        # ───────────────────────────────────────────────────────────
        # Elemento:           flash("No se pudo localizar el archivo del documento solicitado.", "error")
        # Comentario técnico: Informa al usuario que el documento no pudo localizarse sin exponer rutas internas.
        # Función técnica:    Mantiene oculta la estructura privada del servidor.
        # Rol arquitectónico: Notificación segura de error de archivo.
        # Diccionario:
        #   - flash: envía el mensaje temporal de error.
        # ───────────────────────────────────────────────────────────
        flash("No se pudo localizar el archivo del documento solicitado.", "error")

        # ───────────────────────────────────────────────────────────
        # Elemento:           return redirect(url_for('documento.ver_documento', id_texto=str(plantilla_id)))
        # Comentario técnico: Redirige a la página del documento.
        # Función técnica:    Evita errores 500 cuando falta el nombre del archivo.
        # Rol arquitectónico: Salida controlada ante archivo no localizado.
        # Diccionario:
        #   - redirect: redirección hacia documento.ver_documento.
        # ───────────────────────────────────────────────────────────
        return redirect(url_for('documento.ver_documento', id_texto=str(plantilla_id)))

    # ───────────────────────────────────────────────────────────
    # Elemento:           nombre_archivo = os.path.basename(plantilla.archivo_word)
    # Comentario técnico: Extrae únicamente el nombre base del archivo para evitar recorridos de directorio.
    # Función técnica:    Garantiza que solo se busque un archivo directo dentro de RUTA_WORD_PRIVADA.
    # Rol arquitectónico: Saneamiento de ruta de archivo en la capa Controlador.
    # Diccionario:
    #   - os.path.basename: devuelve solo el nombre del archivo eliminando cualquier segmento de carpeta.
    # ───────────────────────────────────────────────────────────
    nombre_archivo = os.path.basename(plantilla.archivo_word)

    # ───────────────────────────────────────────────────────────
    # Elemento:           ruta_completa = os.path.join(RUTA_WORD_PRIVADA, nombre_archivo)
    # Comentario técnico: Construye la ruta completa dentro de la carpeta privada RUTA_WORD_PRIVADA.
    # Función técnica:    Permite comprobar en el servidor si el archivo físico existe antes de enviarlo.
    # Rol arquitectónico: Acceso exclusivo al almacén privado configurado en database/config.py.
    # Diccionario:
    #   - os.path.join: une la carpeta privada y el nombre del archivo con el separador del sistema.
    # ───────────────────────────────────────────────────────────
    ruta_completa = os.path.join(RUTA_WORD_PRIVADA, nombre_archivo)

    # ───────────────────────────────────────────────────────────
    # Elemento:           if not os.path.isfile(ruta_completa):
    # Comentario técnico: Verifica que el archivo Word exista físicamente en la carpeta privada.
    # Función técnica:    Previene excepciones de archivo no encontrado al llamar a send_from_directory.
    # Rol arquitectónico: Validación de existencia física en la capa Controlador.
    # Diccionario:
    #   - os.path.isfile: devuelve True si la ruta corresponde a un archivo real en disco.
    # ───────────────────────────────────────────────────────────
    if not os.path.isfile(ruta_completa):
        # ───────────────────────────────────────────────────────────
        # Elemento:           flash("El archivo del documento no se encuentra disponible en este momento.", "error")
        # Comentario técnico: Informa al usuario sin revelar rutas físicas ni nombres internos de almacenamiento.
        # Función técnica:    Mantiene la confidencialidad del almacén privado.
        # Rol arquitectónico: Respuesta segura ante ausencia física del archivo.
        # Diccionario:
        #   - almacén privado: carpeta del servidor que no es accesible directamente por URL.
        # ───────────────────────────────────────────────────────────
        flash("El archivo del documento no se encuentra disponible en este momento.", "error")

        # ───────────────────────────────────────────────────────────
        # Elemento:           return redirect(url_for('documento.ver_documento', id_texto=str(plantilla_id)))
        # Comentario técnico: Redirige a la página del documento.
        # Función técnica:    Retorna a una pantalla válida si el archivo físico falta.
        # Rol arquitectónico: Salida controlada ante archivo ausente.
        # Diccionario:
        #   - redirect: redirección hacia documento.ver_documento.
        # ───────────────────────────────────────────────────────────
        return redirect(url_for('documento.ver_documento', id_texto=str(plantilla_id)))

    # ───────────────────────────────────────────────────────────
    # Elemento:           nombre_descarga = f"{plantilla.nombre}.docx" if plantilla.nombre else "documento.docx"
    # Comentario técnico: Construye un nombre legible de descarga basado en el nombre comercial de la plantilla.
    # Función técnica:    Evita exponer al navegador el nombre interno UUID almacenado en el servidor.
    # Rol arquitectónico: Protección de nombres internos de almacenamiento en la capa Controlador.
    # Diccionario:
    #   - nombre_descarga: nombre sugerido al navegador para guardar el archivo descargado.
    # ───────────────────────────────────────────────────────────
    nombre_descarga = f"{plantilla.nombre}.docx" if plantilla.nombre else "documento.docx"

    # ───────────────────────────────────────────────────────────
    # Elemento:           flash("Descarga iniciada. Será redirigido al panel del cliente.", "info")
    # Comentario técnico: Registra el aviso aprobado sobre la redirección al panel del cliente tras iniciar la descarga.
    # Función técnica:    Conserva el comportamiento informativo esperado por CU-07.
    # Rol arquitectónico: Retroalimentación al usuario en la capa Controlador.
    # Diccionario:
    #   - flash: almacena el mensaje informativo para la siguiente vista.
    # ───────────────────────────────────────────────────────────
    flash("Descarga iniciada. Será redirigido al panel del cliente.", "info")

    # ───────────────────────────────────────────────────────────
    # Elemento:           respuesta = make_response(send_from_directory(RUTA_WORD_PRIVADA, nombre_archivo, as_attachment=True, download_name=nombre_descarga))
    # Comentario técnico: Envía el archivo Word desde RUTA_WORD_PRIVADA como adjunto descargable con nombre legible.
    # Función técnica:    Entrega el documento autorizado sin exponer la ruta física privada al navegador.
    # Rol arquitectónico: Entrega segura de archivo privado desde la capa Controlador.
    # Diccionario:
    #   - as_attachment=True: indica al navegador que descargue el archivo en lugar de abrirlo en línea.
    #   - download_name: define el nombre visible del archivo descargado.
    # ───────────────────────────────────────────────────────────
    respuesta = make_response(send_from_directory(RUTA_WORD_PRIVADA, nombre_archivo, as_attachment=True, download_name=nombre_descarga))

    # ───────────────────────────────────────────────────────────
    # Elemento:           return _sin_cache(respuesta)
    # Comentario técnico: Aplica cabeceras anti-caché a la respuesta de descarga antes de enviarla.
    # Función técnica:    Impide que el navegador o proxies almacenen en caché el documento descargado.
    # Rol arquitectónico: Protección final de privacidad en la descarga de CU-07.
    # Diccionario:
    #   - _sin_cache: función que agrega Cache-Control, Pragma y Expires a la respuesta.
    # ───────────────────────────────────────────────────────────
    return _sin_cache(respuesta)
