# ═══════════════════════════════════════════════════════════
# ARCHIVO:    controllers/compra.py
# FUNCIÓN:    Blueprint de compra simulada y descarga autorizada de documentos (CU-07)
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# VERSIÓN:    1.0 (Incremento CU-07)
# ═══════════════════════════════════════════════════════════

# ───────────────────────────────────────────────────────────
# Elemento:           import os
# >>> INICIO ADENDO INCREMENTO CU-08
from datetime import datetime
# <<< FIN ADENDO INCREMENTO CU-08
# Comentario técnico: Importa el módulo del sistema operativo para comprobar la existencia de archivos en el servidor.
# Función técnica:    Permite construir la ruta segura hacia RUTA_WORD_PRIVADA y verificar si el archivo Word existe antes de enviarlo.
# Rol arquitectónico: Dependencia de apoyo de la capa Controlador para validar archivos privados sin exponer rutas al navegador.
# Diccionario:
#   - os: módulo estándar de Python para operar con rutas y archivos del sistema operativo.
# ───────────────────────────────────────────────────────────
import os
# >>> INICIO ADENDO INCREMENTO CU-08
from datetime import datetime
# <<< FIN ADENDO INCREMENTO CU-08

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
# >>> INICIO ADENDO INCREMENTO CU-08
from auxiliares_controlador import requiere_rol
# <<< FIN ADENDO INCREMENTO CU-08
# Comentario técnico: Importa la función de apoyo que verifica si existe una sesión autenticada.
# Función técnica:    Redirige a /ingreso cuando el usuario no ha iniciado sesión, antes de ejecutar cualquier lógica de ruta.
# Rol arquitectónico: Barrera de autenticación obligatoria en la capa Controlador.
# Diccionario:
#   - requiere_sesion: función que devuelve una redirección a ingreso si no hay sesión, o None si está autenticado.
# ───────────────────────────────────────────────────────────
from auxiliares_controlador import requiere_sesion
# >>> INICIO ADENDO INCREMENTO CU-08
from auxiliares_controlador import requiere_rol
# <<< FIN ADENDO INCREMENTO CU-08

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
# Elemento:           def _preparar_plantilla_vista(resultado_plt):
    precio_num = resultado_plt.get("precio", 0) or 0
    precio_texto = f"${precio_num:,.0f}".replace(",", ".")
    nombre_portada = resultado_plt.get("portada", "")
    ruta_portada = os.path.join(current_app.root_path, "static", "plantillas", nombre_portada) if nombre_portada else ""
    portada_existe = bool(nombre_portada and os.path.isfile(ruta_portada))
    return {"id": resultado_plt.get("id"), "nombre": resultado_plt.get("nombre"), "version": resultado_plt.get("version"), "descripcion": resultado_plt.get("descripcion"), "categoria": resultado_plt.get("categoria"), "precio": precio_num, "precio_texto": precio_texto, "portada": nombre_portada, "portada_existe": portada_existe}


def _preparar_plantilla_vista(resultado_plt):
    precio_num = resultado_plt.get("precio", 0) or 0
    precio_texto = f"${precio_num:,.0f}".replace(",", ".")
    nombre_portada = resultado_plt.get("portada", "")
    ruta_portada = os.path.join(current_app.root_path, "static", "plantillas", nombre_portada) if nombre_portada else ""
    portada_existe = bool(nombre_portada and os.path.isfile(ruta_portada))
    return {"id": resultado_plt.get("id"), "nombre": resultado_plt.get("nombre"), "version": resultado_plt.get("version"), "descripcion": resultado_plt.get("descripcion"), "categoria": resultado_plt.get("categoria"), "precio": precio_num, "precio_texto": precio_texto, "portada": nombre_portada, "portada_existe": portada_existe}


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
    plantilla_vista = _preparar_plantilla_vista(resultado_plt)

    exito_prev, ya_comprada = Compra.ya_fue_comprada(usuario_id, plantilla_id)

    if not exito_prev:
        respuesta = make_response(render_template('compra.html', plantilla=plantilla_vista, compra_exitosa=False, ya_comprada=False, opcion_seleccionada=None, estado_alerta="error", mensaje_alerta="No se pudo verificar el estado de compra. Intente nuevamente más tarde."))
        return _sin_cache(respuesta)


    if ya_comprada:
        respuesta = make_response(render_template('compra.html', plantilla=plantilla_vista, compra_exitosa=True, ya_comprada=True, opcion_seleccionada=None, estado_alerta="info", mensaje_alerta="Esta plantilla ya fue comprada. Puede descargar su documento o ir al panel del cliente."))
        return _sin_cache(respuesta)


    opcion = request.form.get('opcion_simulacion', '').strip().lower()

    if opcion == "exito":
        precio_pagado = resultado_plt["precio"]
        exito_reg, codigo_reg = Compra.registrar(usuario_id, plantilla_id, precio_pagado)
        if exito_reg:
            # >>> INICIO ADENDO AJUSTES GENERALES — redirección al panel tras simulación exitosa
            # ───────────────────────────────────────────────────────────
            # Elemento:           flash(..., "exito") y redirect(url_for('compra.panel_cliente'))
            # Comentario técnico: Emite el mensaje de compra exitosa y redirige al Panel del Cliente (CU-08).
            # Función técnica:    Muestra el resultado en la siguiente pantalla y evita reenvío del formulario.
            # Rol arquitectónico: Flujo de redirección post-simulación en la capa Controlador.
            # Diccionario:
            #   - panel_cliente: endpoint del Panel del Cliente donde se consulta el historial de compras.
            # ───────────────────────────────────────────────────────────
            flash("Pago exitoso. Su compra fue registrada correctamente.", "exito")
            return _sin_cache(redirect(url_for('compra.panel_cliente')))
            # <<< FIN ADENDO AJUSTES GENERALES

        if codigo_reg == Compra.DUPLICADA:
            respuesta = make_response(render_template('compra.html', plantilla=plantilla_vista, compra_exitosa=True, ya_comprada=True, opcion_seleccionada=None, estado_alerta="info", mensaje_alerta="Esta plantilla ya fue comprada. Puede descargar su documento o ir al panel del cliente."))
            return _sin_cache(respuesta)

        if codigo_reg == Compra.NO_EXISTE or codigo_reg is None:
            flash("La plantilla solicitada no está disponible.", "error")
            return redirect(url_for('documento.inicio'))
        respuesta = make_response(render_template('compra.html', plantilla=plantilla_vista, compra_exitosa=False, ya_comprada=False, opcion_seleccionada="exito", estado_alerta="error", mensaje_alerta="Ocurrió un error en la base de datos al registrar la compra. Intente nuevamente más tarde."))
        return _sin_cache(respuesta)


    if opcion == "no_aprobado":
        # >>> INICIO ADENDO INCREMENTO CU-08
        Compra.registrar_intento_fallido(usuario_id, plantilla_id, "NO_APROBADO")
        # <<< FIN ADENDO INCREMENTO CU-08
        # >>> INICIO ADENDO AJUSTES GENERALES — redirección al panel tras pago no aprobado
        flash("Pago no aprobado. Puede intentar nuevamente con otra opción.", "error")
        return _sin_cache(redirect(url_for('compra.panel_cliente')))
        # <<< FIN ADENDO AJUSTES GENERALES


    if opcion == "excepcion":
        # >>> INICIO ADENDO INCREMENTO CU-08
        Compra.registrar_intento_fallido(usuario_id, plantilla_id, "EXCEPCION")
        # <<< FIN ADENDO INCREMENTO CU-08
        # >>> INICIO ADENDO AJUSTES GENERALES — redirección al panel tras excepción del sistema
        flash("Excepción del sistema. Ocurrió un error durante el procesamiento del pago.", "advertencia")
        return _sin_cache(redirect(url_for('compra.panel_cliente')))
        # <<< FIN ADENDO AJUSTES GENERALES


    respuesta = make_response(render_template('compra.html', plantilla=plantilla_vista, compra_exitosa=False, ya_comprada=False, opcion_seleccionada=None, estado_alerta="error", mensaje_alerta="Debe seleccionar una opción de simulación válida."))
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
    # Elemento:           # >>> INICIO ADENDO INCREMENTO CU-08
    exito_val, resultado_val = Compra.validar_descarga_cliente(usuario_id, plantilla_id)
    if not exito_val:
        mensaje = "No tiene autorización para descargar este documento o la plantilla no está activa." if resultado_val == Compra.NO_EXISTE else "Ocurrió un error al verificar su compra. Intente nuevamente más tarde."
        flash(mensaje, "error")
        return redirect(url_for('compra.panel_cliente'))
    nombre_archivo = os.path.basename(resultado_val["archivo_word"]) if resultado_val.get("archivo_word") else ""
    nombre_comercial = resultado_val.get("nombre", "")
    if not nombre_archivo:
        flash("No se pudo localizar el archivo del documento solicitado.", "error")
        return redirect(url_for('compra.panel_cliente'))
    ruta_completa = os.path.join(RUTA_WORD_PRIVADA, nombre_archivo)
    if not os.path.isfile(ruta_completa):
        flash("El archivo del documento no se encuentra disponible en este momento.", "error")
        return redirect(url_for('compra.panel_cliente'))
    nombre_descarga = f"{nombre_comercial}.docx" if nombre_comercial else "documento.docx"
    respuesta = make_response(send_from_directory(RUTA_WORD_PRIVADA, nombre_archivo, as_attachment=True, download_name=nombre_descarga))
    return _sin_cache(respuesta)
    # <<< FIN ADENDO INCREMENTO CU-08

    exito_cmp, resultado_cmp = Compra.obtener_compra_para_descarga(usuario_id, plantilla_id)
    # Comentario técnico: Consulta al Modelo Compra si el usuario autenticado es el comprador de la plantilla solicitada.
    # Función técnica:    Verifica la propiedad de la compra antes de cualquier acceso al archivo físico.
    # Rol arquitectónico: Autorización de descarga delegada al Modelo Compra (MVC).
    # Diccionario:
    #   - obtener_compra_para_descarga: método de Compra que devuelve (True, dict) si el usuario compró la plantilla.
    # ───────────────────────────────────────────────────────────
    # >>> INICIO ADENDO INCREMENTO CU-08
    exito_val, resultado_val = Compra.validar_descarga_cliente(usuario_id, plantilla_id)
    if not exito_val:
        mensaje = "No tiene autorización para descargar este documento o la plantilla no está activa." if resultado_val == Compra.NO_EXISTE else "Ocurrió un error al verificar su compra. Intente nuevamente más tarde."
        flash(mensaje, "error")
        return redirect(url_for('compra.panel_cliente'))
    nombre_archivo = os.path.basename(resultado_val["archivo_word"]) if resultado_val.get("archivo_word") else ""
    nombre_comercial = resultado_val.get("nombre", "")
    if not nombre_archivo:
        flash("No se pudo localizar el archivo del documento solicitado.", "error")
        return redirect(url_for('compra.panel_cliente'))
    ruta_completa = os.path.join(RUTA_WORD_PRIVADA, nombre_archivo)
    if not os.path.isfile(ruta_completa):
        flash("El archivo del documento no se encuentra disponible en este momento.", "error")
        return redirect(url_for('compra.panel_cliente'))
    nombre_descarga = f"{nombre_comercial}.docx" if nombre_comercial else "documento.docx"
    respuesta = make_response(send_from_directory(RUTA_WORD_PRIVADA, nombre_archivo, as_attachment=True, download_name=nombre_descarga))
    return _sin_cache(respuesta)
    # <<< FIN ADENDO INCREMENTO CU-08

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

# ───────────────────────────────────────────────────────────
# Elemento:           @compra_bp.route('/panel-cliente', methods=['GET'])
# Comentario técnico: Reserva la ruta temporal del panel del cliente siguiendo la convención de /recuperar.
# Función técnica:    Permite enlazar y redirigir hacia el panel del cliente sin implementarlo aún.
# Rol arquitectónico: Ruta temporal reservada de navegación en la capa Controlador (CU-07).
# Diccionario:
#   - panel_cliente: endpoint temporal reservado para el incremento futuro del panel del cliente.
# ───────────────────────────────────────────────────────────
# >>> INICIO ADENDO INCREMENTO CU-08
@compra_bp.route('/panel-cliente', methods=['GET'])
def panel_cliente():
    redireccion = requiere_rol('CLIENTE')
    if redireccion:
        return redireccion
    usuario_id = session.get('cliente_id')
    nombre = request.args.get('nombre', '')
    estado = request.args.get('estado', 'Todos')
    orden = request.args.get('orden', 'DESC')
    exito, resultado = Compra.consultar_historial_cliente(usuario_id, nombre=nombre, estado=estado, orden=orden)
    registros = []
    if not exito:
        flash("Ocurrió un error al consultar el historial de compras. Intente nuevamente más tarde.", "error")
    else:
        for item in resultado:
            fecha_raw = item.get("fecha", "") or ""
            try:
                fecha_fmt = datetime.strptime(fecha_raw[:10], "%Y-%m-%d").strftime("%d/%m/%Y")
            except ValueError:
                fecha_fmt = fecha_raw
            registros.append({
                "fecha": fecha_fmt,
                "plantilla_id": item.get("plantilla_id"),
                "plantilla_nombre": item.get("plantilla_nombre"),
                "estado": item.get("estado"),
            })
    sin_filtros = (not nombre.strip()) and (estado in ("", "Todos"))
    respuesta = make_response(render_template(
        'panel_cliente.html',
        registros=registros,
        nombre=nombre.strip(),
        estado=estado if estado in ("Todos", "Éxito", "No procesado", "Excepción del sistema") else "Todos",
        orden="ASC" if orden.strip().upper() == "ASC" else "DESC",
        sin_filtros=sin_filtros,
    ))
    return _sin_cache(respuesta)
# <<< FIN ADENDO INCREMENTO CU-08

# >>> INICIO ADENDO INCREMENTO 9 — Ruta del Panel del Administrador (CU-09)
# ───────────────────────────────────────────────────────────
# Elemento:           @compra_bp.route('/panel-administrador', methods=['GET'])
# Comentario técnico: Define la ruta GET del Panel del Administrador dentro del Blueprint de compras.
# Función técnica:    Atiende la consulta administrativa de compras e intentos fallidos de todos los clientes.
# Rol arquitectónico: Punto de entrada HTTP GET del Incremento 9 (CU-09) en la capa Controlador.
# Diccionario:
#   - /panel-administrador: URL protegida exclusiva para usuarios con rol ADMINISTRADOR.
# ───────────────────────────────────────────────────────────
@compra_bp.route('/panel-administrador', methods=['GET'])
def panel_administrador():
    redireccion = requiere_rol('ADMINISTRADOR')
    if redireccion:
        return redireccion
    plantilla = request.args.get('plantilla', '').strip()
    cliente = request.args.get('cliente', '').strip()
    estado_raw = request.args.get('estado', 'Todos').strip()
    estado = estado_raw if estado_raw in ("Todos", "Éxito", "No procesado", "Excepción del sistema") else "Todos"
    orden_raw = request.args.get('orden', 'DESC').strip().upper()
    orden = "ASC" if orden_raw == "ASC" else "DESC"
    exito, resultado = Compra.listar_todas_admin(plantilla=plantilla, cliente=cliente, estado=estado, orden=orden)
    registros = []
    if not exito:
        flash("Ocurrió un error al consultar el historial administrativo. Intente nuevamente más tarde.", "excepcion")
    else:
        for item in resultado:
            fecha_raw = item.get("fecha", "") or ""
            try:
                fecha_fmt = datetime.strptime(fecha_raw[:10], "%Y-%m-%d").strftime("%d/%m/%Y")
            except ValueError:
                fecha_fmt = fecha_raw
            registros.append({
                "fecha": fecha_fmt,
                "cliente_nombre": item.get("cliente_nombre"),
                "cliente_correo": item.get("cliente_correo"),
                "plantilla_nombre": item.get("plantilla_nombre"),
                "estado": item.get("estado"),
            })
    sin_filtros = (not plantilla) and (not cliente) and (estado == "Todos")
    respuesta = make_response(render_template(
        'panel_administrador.html',
        registros=registros,
        plantilla=plantilla,
        cliente=cliente,
        estado=estado,
        orden=orden,
        sin_filtros=sin_filtros,
    ))
    return _sin_cache(respuesta)
# <<< FIN ADENDO INCREMENTO 9
