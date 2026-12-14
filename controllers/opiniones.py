# ═══════════════════════════════════════════════════════════
# ARCHIVO:    controllers/opiniones.py
# FUNCIÓN:    Blueprint para gestión de opiniones y valoraciones (CU-10)
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# VERSIÓN:    1.0 (Incremento 10)
# ═══════════════════════════════════════════════════════════

from flask import Blueprint, flash, make_response, redirect, render_template, request, session, url_for
from auxiliares_controlador import requiere_rol
from logic.opinion import Opinion

# >>> INICIO ADENDO INCREMENTO 10
# ───────────────────────────────────────────────────────────
# Elemento:           Blueprint opiniones_bp
# Comentario técnico: Agrupa las rutas de opiniones para clientes y administradores bajo el prefijo /opiniones.
# Función técnica:    Conecta las peticiones HTTP de CU-10 con el Modelo Opinion y las vistas correspondientes.
# Rol arquitectónico: Capa Controlador (MVC) sin SQL directo ni reglas de negocio.
# Diccionario:
#   - requiere_rol: función que verifica la sesión y el rol autorizado antes de ejecutar la ruta.
#   - _sin_cache: añade cabeceras HTTP para evitar que el navegador guarde en caché páginas privadas.
# ───────────────────────────────────────────────────────────
opiniones_bp = Blueprint('opiniones', __name__, url_prefix='/opiniones')


def _convertir_id(texto):
    if not isinstance(texto, str) or not texto.strip().isdigit():
        return None
    valor = int(texto.strip())
    return valor if valor > 0 else None


def _sin_cache(respuesta):
    respuesta.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    respuesta.headers["Pragma"] = "no-cache"
    return respuesta


@opiniones_bp.route('/cliente')
def opiniones_cliente():
    redireccion = requiere_rol('CLIENTE')
    if redireccion:
        return redireccion

    usuario_id = session.get('cliente_id')
    exito, resultado = Opinion.listar_pendientes_cliente(usuario_id)
    if not exito:
        flash("No fue posible consultar sus documentos pendientes de opinión.", "error")
        pendientes = []
    else:
        pendientes = resultado

    return _sin_cache(make_response(render_template('opiniones_cliente.html', pendientes=pendientes)))


@opiniones_bp.route('/registrar/<id_texto>', methods=['POST'])
def registrar_opinion(id_texto):
    redireccion = requiere_rol('CLIENTE')
    if redireccion:
        return redireccion

    plantilla_id = _convertir_id(id_texto)
    if plantilla_id is None:
        flash("El identificador del documento no es válido.", "error")
        return redirect(url_for('opiniones.opiniones_cliente'))

    opinion = Opinion()
    opinion.usuario_id = session.get('cliente_id')
    opinion.plantilla_id = plantilla_id
    opinion.calificacion = request.form.get('calificacion', '')
    opinion.comentario = request.form.get('comentario', '')

    exito, codigo = opinion.registrar()
    if exito:
        flash("Su opinión fue registrada correctamente.", "exito")
    elif codigo == Opinion.SIN_COMPRA:
        flash("Solo puede opinar sobre documentos que haya adquirido exitosamente.", "error")
    elif codigo == Opinion.DUPLICADA:
        flash("Ya registró una opinión para este documento.", "error")
    elif codigo == Opinion.ERROR_BD:
        flash("Ocurrió un error al guardar su opinión. Intente nuevamente más tarde.", "error")
    else:
        flash(codigo, "error")

    return redirect(url_for('opiniones.opiniones_cliente'))


@opiniones_bp.route('/admin')
def opiniones_admin():
    redireccion = requiere_rol('ADMINISTRADOR')
    if redireccion:
        return redireccion

    exito, resultado = Opinion.listar_administrador()
    if not exito:
        flash("No fue posible consultar las opiniones registradas.", "error")
        opiniones = []
    else:
        opiniones = resultado

    return _sin_cache(make_response(render_template('opiniones_admin.html', opiniones=opiniones)))


@opiniones_bp.route('/estado/<id_texto>', methods=['POST'])
def cambiar_estado_opinion(id_texto):
    redireccion = requiere_rol('ADMINISTRADOR')
    if redireccion:
        return redireccion

    opinion_id = _convertir_id(id_texto)
    if opinion_id is None:
        flash("El identificador de la opinión no es válido.", "error")
        return redirect(url_for('opiniones.opiniones_admin'))

    nuevo_estado = request.form.get('nuevo_estado', '').strip()
    exito, codigo = Opinion.cambiar_estado(opinion_id, nuevo_estado)
    if exito:
        flash("El estado de la opinión fue actualizado correctamente.", "exito")
    elif codigo == Opinion.NO_EXISTE:
        flash("La opinión solicitada no existe.", "error")
    else:
        flash("No fue posible actualizar el estado de la opinión.", "error")

    return redirect(url_for('opiniones.opiniones_admin'))


@opiniones_bp.route('/eliminar/<id_texto>', methods=['POST'])
def eliminar_opinion(id_texto):
    redireccion = requiere_rol('ADMINISTRADOR')
    if redireccion:
        return redireccion

    opinion_id = _convertir_id(id_texto)
    if opinion_id is None:
        flash("El identificador de la opinión no es válido.", "error")
        return redirect(url_for('opiniones.opiniones_admin'))

    exito, codigo = Opinion.eliminar(opinion_id)
    if exito:
        flash("La opinión fue eliminada correctamente.", "exito")
    elif codigo == Opinion.NO_EXISTE:
        flash("La opinión solicitada no existe.", "error")
    else:
        flash("No fue posible eliminar la opinión.", "error")

    return redirect(url_for('opiniones.opiniones_admin'))
# <<< FIN ADENDO INCREMENTO 10
