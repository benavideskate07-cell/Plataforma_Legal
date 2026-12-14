# ═══════════════════════════════════════════════════════════
# ARCHIVO:    controllers/documento.py
# FUNCIÓN:    Blueprint público para la página principal (CU-05) y la página del documento (CU-06)
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# VERSIÓN:    1.0 (Incremento 6)
# ═══════════════════════════════════════════════════════════

import os
from flask import Blueprint, current_app, flash, redirect, render_template, request, session, url_for
from logic.compra import Compra
from logic.plantilla import Plantilla

# >>> INICIO ADENDO INCREMENTO 6
# ───────────────────────────────────────────────────────────
# Elemento:           Blueprint documento_bp
# Comentario técnico: Crea el grupo de rutas públicas de la tienda y del detalle del documento sin prefijo de URL.
# Función técnica:    Permite registrar las rutas "/" y "/plantilla/<id_texto>" en app.py manteniendo la separación MVC.
# Rol arquitectónico: Agrupador de rutas públicas de la capa Controlador para CU-05 y CU-06.
# Diccionario:
#   - Blueprint: módulo de Flask que agrupa rutas relacionadas para conectarlas luego a la aplicación principal.
#   - documento_bp: variable que representa el Blueprint público de documentos.
# ───────────────────────────────────────────────────────────
documento_bp = Blueprint('documento', __name__)


# ───────────────────────────────────────────────────────────
# Elemento:           Función auxiliar _convertir_id(texto)
# Comentario técnico: Convierte el parámetro de texto recibido en la URL a un número entero positivo válido.
# Función técnica:    Devuelve el entero si texto representa un número mayor que 0; en caso contrario devuelve None.
# Rol arquitectónico: Validación de formato de entrada en la capa Controlador antes de consultar al Modelo.
# Diccionario:
#   - int(): función de Python que convierte un texto numérico en número entero.
#   - ValueError: error que ocurre cuando se intenta convertir un texto que no es un número.
# ───────────────────────────────────────────────────────────
def _convertir_id(texto):
    if not isinstance(texto, str) or not texto.strip().isdigit():
        return None
    valor = int(texto.strip())
    return valor if valor > 0 else None


# ───────────────────────────────────────────────────────────
# Elemento:           @documento_bp.route('/') y def inicio()
# Comentario técnico: Conecta la ruta raíz "/" con la función inicio, consultando las plantillas activas y preparándolas para index.html.
# Función técnica:    Recibe los parámetros opcionales busqueda y categoria desde request.args, invoca Plantilla.listar_activas(busqueda, categoria), formatea precio_texto y verifica portada_existe en static/plantillas/, y devuelve render_template('index.html', ...).
# Rol arquitectónico: Controlador de la página principal (CU-05) bajo arquitectura MVC; no ejecuta SQL ni valida reglas de negocio.
# Diccionario:
#   - request.args: diccionario de Flask con los parámetros enviados en la URL.
#   - precio_texto: precio formateado en pesos colombianos legibles para la vista.
#   - portada_existe: indicador booleano que confirma si la imagen existe físicamente en static/plantillas/.
# ───────────────────────────────────────────────────────────
@documento_bp.route('/')
def inicio():
    busqueda = request.args.get('busqueda', '')
    categoria = request.args.get('categoria', '')

    exito, resultado = Plantilla.listar_activas(busqueda=busqueda, categoria=categoria)

    if not exito:
        flash("No se pudo cargar el catálogo en este momento. Intente nuevamente más tarde.", "error")
        plantillas_preparadas = []
    else:
        plantillas_preparadas = []
        for item in resultado:
            precio_num = item.get("precio", 0) or 0
            precio_texto = f"${precio_num:,.0f}".replace(",", ".")

            nombre_portada = item.get("portada", "")
            ruta_portada = (
                os.path.join(current_app.root_path, "static", "plantillas", nombre_portada)
                if nombre_portada
                else ""
            )
            portada_existe = bool(nombre_portada and os.path.isfile(ruta_portada))

            plantillas_preparadas.append({
                "id": item.get("id"),
                "nombre": item.get("nombre"),
                "version": item.get("version"),
                "descripcion": item.get("descripcion"),
                "categoria": item.get("categoria"),
                "precio": precio_num,
                "precio_texto": precio_texto,
                "portada": nombre_portada,
                "portada_existe": portada_existe,
                "fecha_registro": item.get("fecha_registro"),
            })

    return render_template(
        'index.html',
        plantillas=plantillas_preparadas,
        busqueda=busqueda.strip(),
        categoria=categoria,
        categorias=Plantilla.CATEGORIAS_VALIDAS,
    )


# ───────────────────────────────────────────────────────────
# Elemento:           @documento_bp.route('/plantilla/<id_texto>') y def ver_documento(id_texto)
# Comentario técnico: Atiende la ruta pública de detalle del documento, validando el identificador y consultando al Modelo.
# Función técnica:    Convierte id_texto con _convertir_id; si es inválido, muestra flash y redirige a documento.inicio. Si es válido, invoca Plantilla.obtener_activa_por_id(id_plantilla); si no existe o hay ERROR_BD, muestra flash y redirige a documento.inicio; si existe, prepara precio_texto y portada_existe y renderiza templates/documento.html.
# Rol arquitectónico: Controlador de la página del documento (CU-06) bajo arquitectura MVC, sin SQL directo ni exposición de archivo_word.
# Diccionario:
#   - <id_texto>: parámetro de texto en la URL que evita errores 404 genéricos ante valores no numéricos.
#   - NO_EXISTE: constante del Modelo que indica que la plantilla no existe o no está ACTIVO.
#   - ERROR_BD: constante del Modelo que indica una falla técnica en SQLite.
# ───────────────────────────────────────────────────────────
@documento_bp.route('/plantilla/<id_texto>')
def ver_documento(id_texto):
    id_plantilla = _convertir_id(id_texto)
    if id_plantilla is None:
        flash("El identificador de la plantilla no es válido.", "error")
        return redirect(url_for('documento.inicio'))

    exito, resultado = Plantilla.obtener_activa_por_id(id_plantilla)
    if not exito:
        if resultado == Plantilla.NO_EXISTE:
            flash("La plantilla solicitada no está disponible.", "error")
        else:
            flash("Ocurrió un error al consultar la plantilla. Intente nuevamente más tarde.", "error")
        return redirect(url_for('documento.inicio'))

    precio_num = resultado.get("precio", 0) or 0
    precio_texto = f"${precio_num:,.0f}".replace(",", ".")

    nombre_portada = resultado.get("portada", "")
    ruta_portada = (
        os.path.join(current_app.root_path, "static", "plantillas", nombre_portada)
        if nombre_portada
        else ""
    )
    portada_existe = bool(nombre_portada and os.path.isfile(ruta_portada))

    plantilla_vista = {
        "id": resultado.get("id"),
        "nombre": resultado.get("nombre"),
        "version": resultado.get("version"),
        "descripcion": resultado.get("descripcion"),
        "categoria": resultado.get("categoria"),
        "precio": precio_num,
        "precio_texto": precio_texto,
        "portada": nombre_portada,
        "portada_existe": portada_existe,
        "fecha_registro": resultado.get("fecha_registro"),
    }

    # ───────────────────────────────────────────────────────────
    # Incremento CU-07: Verificación de compra previa para usuarios autenticados
    # ───────────────────────────────────────────────────────────
    # Elemento:           ya_comprada = False
    # Comentario técnico: Inicializa el indicador de compra previa en False por defecto para visitantes o usuarios sin compra.
    # Función técnica:    Garantiza que la Vista reciba siempre la bandera ya_comprada sin alterar el flujo de visitantes.
    # Rol arquitectónico: Preparación de estado de compra en la capa Controlador (CU-07).
    # Diccionario:
    #   - ya_comprada: booleano que indica si el usuario autenticado ya adquirió la plantilla.
    # ───────────────────────────────────────────────────────────
    ya_comprada = False

    # ───────────────────────────────────────────────────────────
    # Elemento:           usuario_id = session.get('cliente_id')
    # Comentario técnico: Lee el identificador del usuario autenticado desde la sesión si existe.
    # Función técnica:    Permite distinguir entre visitante (None) y usuario autenticado sin bloquear el acceso público.
    # Rol arquitectónico: Verificación condicional de sesión en la ruta pública del documento.
    # Diccionario:
    #   - session.get('cliente_id'): devuelve el id del usuario autenticado o None si es visitante.
    # ───────────────────────────────────────────────────────────
    usuario_id = session.get('cliente_id')

    # ───────────────────────────────────────────────────────────
    # Elemento:           if usuario_id:
    # Comentario técnico: Comprueba si existe un usuario autenticado antes de consultar compras previas.
    # Función técnica:    Evita consultar la tabla compras cuando quien visita la página es un usuario anónimo.
    # Rol arquitectónico: Control de casos A, B y C de CU-07 en la capa Controlador.
    # Diccionario:
    #   - if usuario_id: condición verdadera únicamente cuando hay sesión autenticada.
    # ───────────────────────────────────────────────────────────
    if usuario_id:
        # ───────────────────────────────────────────────────────────
        # Elemento:           exito_compra, resultado_compra = Compra.ya_fue_comprada(usuario_id, id_plantilla)
        # Comentario técnico: Consulta al Modelo Compra si el usuario autenticado ya adquirió esta plantilla.
        # Función técnica:    Obtiene (True, True) si ya fue comprada, (True, False) si no, o (False, ERROR_BD) si falló SQLite.
        # Rol arquitectónico: Integración de verificación inicial de compra en la capa Controlador (CU-07).
        # Diccionario:
        #   - Compra.ya_fue_comprada: método del Modelo Compra que valida la combinación usuario_id + plantilla_id.
        # ───────────────────────────────────────────────────────────
        exito_compra, resultado_compra = Compra.ya_fue_comprada(usuario_id, id_plantilla)

        # ───────────────────────────────────────────────────────────
        # Elemento:           if exito_compra:
        # Comentario técnico: Verifica que la consulta al Modelo Compra haya terminado sin error técnico.
        # Función técnica:    Asigna el booleano devuelto por el Modelo a ya_comprada solo cuando la consulta fue exitosa.
        # Rol arquitectónico: Validación de respuesta del Modelo en la capa Controlador.
        # Diccionario:
        #   - exito_compra: booleano True cuando la consulta SQLite se ejecutó correctamente.
        # ───────────────────────────────────────────────────────────
        if exito_compra:
            # ───────────────────────────────────────────────────────────
            # Elemento:           ya_comprada = resultado_compra
            # Comentario técnico: Guarda en ya_comprada el resultado booleano entregado por el Modelo Compra.
            # Función técnica:    Permite que documento.html muestre «Esta plantilla ya fue comprada» o el botón «Comprar».
            # Rol arquitectónico: Transferencia de estado de compra hacia la capa Vista.
            # Diccionario:
            #   - resultado_compra: True si el usuario ya compró la plantilla; False en caso contrario.
            # ───────────────────────────────────────────────────────────
            ya_comprada = resultado_compra

    # >>> INICIO ADENDO INCREMENTO 10
    from logic.opinion import Opinion
    puede_opinar = False
    if session.get('rol') == 'CLIENTE' and session.get('cliente_id'):
        ok_puede, res_puede = Opinion.puede_opinar_cliente(session.get('cliente_id'), id_plantilla)
        puede_opinar = bool(ok_puede and res_puede)

    ok_op, res_op = Opinion.listar_por_documento(id_plantilla)
    opiniones_documento = res_op if ok_op else []
    # <<< FIN ADENDO INCREMENTO 10

    return render_template(
        'documento.html',
        plantilla=plantilla_vista,
        ya_comprada=ya_comprada,
        puede_opinar=puede_opinar,
        opiniones_documento=opiniones_documento,
    )
    # FIN INCREMENTO CU-07
# <<< FIN ADENDO INCREMENTO 6
