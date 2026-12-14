# ═══════════════════════════════════════════════════════════
# ARCHIVO:    logic/opinion.py
# FUNCIÓN:    Modelo de Opiniones y Valoraciones para CU-10
# PROYECTO:   PMV Plataforma Legalis — SENA ADSO
# VERSIÓN:    1.0 (Incremento 10)
# ═══════════════════════════════════════════════════════════

import sqlite3

ESTADOS_VALIDOS = ("No revisada", "Revisada")
ERROR_BD = "ERROR_BD"
NO_EXISTE = "NO_EXISTE"
DUPLICADA = "DUPLICADA"
SIN_COMPRA = "SIN_COMPRA"
LONGITUD_MAX_COMENTARIO = 500


# >>> INICIO ADENDO INCREMENTO 10
# ───────────────────────────────────────────────────────────
# Elemento:           Clase Opinion
# Comentario técnico: Representa una opinión de cliente sobre una plantilla adquirida, con sus validaciones y operaciones en SQLite.
# Función técnica:    Valida calificación (1 a 5) y comentario (1 a 500 caracteres), verifica compra exitosa sin opinión previa, registra, lista y modera opiniones.
# Rol arquitectónico: Entidad principal de la capa Modelo (MVC) para el Caso de Uso CU-10, sin dependencias de Flask.
# Diccionario:
#   - sqlite3.Error: excepción lanzada por SQLite ante un fallo técnico en la base de datos.
#   - ? (marcador): parámetro seguro en SQLite que evita errores de sintaxis e inyección SQL.
# ───────────────────────────────────────────────────────────
class Opinion:
    ESTADOS_VALIDOS = ESTADOS_VALIDOS
    ERROR_BD = ERROR_BD
    NO_EXISTE = NO_EXISTE
    DUPLICADA = DUPLICADA
    SIN_COMPRA = SIN_COMPRA
    LONGITUD_MAX_COMENTARIO = LONGITUD_MAX_COMENTARIO

    def __init__(self):
        self.id = None
        self.usuario_id = None
        self.plantilla_id = None
        self.calificacion = None
        self.comentario = ""
        self.fecha_registro = None
        self.estado = "No revisada"

    def validar_calificacion(self):
        try:
            valor = int(self.calificacion)
        except (TypeError, ValueError):
            return False, "La calificación debe ser un número entero entre 1 y 5."
        if valor < 1 or valor > 5:
            return False, "La calificación debe estar entre 1 y 5 estrellas."
        self.calificacion = valor
        return True, None

    def validar_comentario(self):
        texto = self.comentario.strip() if isinstance(self.comentario, str) else ""
        if len(texto) == 0:
            return False, "El comentario es obligatorio."
        if len(texto) > self.LONGITUD_MAX_COMENTARIO:
            return False, f"El comentario no puede superar los {self.LONGITUD_MAX_COMENTARIO} caracteres."
        self.comentario = texto
        return True, None

    def validar_todo(self):
        ok_cal, msg_cal = self.validar_calificacion()
        if not ok_cal:
            return False, msg_cal
        ok_com, msg_com = self.validar_comentario()
        if not ok_com:
            return False, msg_com
        return True, None

    def registrar(self):
        from database.conexion import obtener_conexion

        ok_val, msg_val = self.validar_todo()
        if not ok_val:
            return False, msg_val

        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()

            cursor.execute(
                "SELECT 1 FROM compras WHERE usuario_id = ? AND plantilla_id = ?",
                (self.usuario_id, self.plantilla_id),
            )
            if cursor.fetchone() is None:
                return False, self.SIN_COMPRA

            cursor.execute(
                "SELECT 1 FROM opiniones WHERE usuario_id = ? AND plantilla_id = ?",
                (self.usuario_id, self.plantilla_id),
            )
            if cursor.fetchone() is not None:
                return False, self.DUPLICADA

            cursor.execute(
                "INSERT INTO opiniones (usuario_id, plantilla_id, calificacion, comentario, estado) "
                "VALUES (?, ?, ?, ?, 'No revisada')",
                (self.usuario_id, self.plantilla_id, self.calificacion, self.comentario),
            )
            self.id = cursor.lastrowid
            conexion.commit()
            return True, self.id
        except sqlite3.IntegrityError:
            return False, self.DUPLICADA
        except sqlite3.Error as error_bd:
            print(f"# Error al registrar opinión: {error_bd}")
            return False, self.ERROR_BD
        finally:
            if conexion:
                conexion.close()

    @classmethod
    def puede_opinar_cliente(cls, usuario_id, plantilla_id):
        from database.conexion import obtener_conexion

        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            cursor.execute(
                "SELECT 1 FROM compras WHERE usuario_id = ? AND plantilla_id = ?",
                (usuario_id, plantilla_id),
            )
            if cursor.fetchone() is None:
                return True, False

            cursor.execute(
                "SELECT 1 FROM opiniones WHERE usuario_id = ? AND plantilla_id = ?",
                (usuario_id, plantilla_id),
            )
            if cursor.fetchone() is not None:
                return True, False

            return True, True
        except sqlite3.Error as error_bd:
            print(f"# Error al verificar elegibilidad de opinión: {error_bd}")
            return False, cls.ERROR_BD
        finally:
            if conexion:
                conexion.close()

    @classmethod
    def listar_pendientes_cliente(cls, usuario_id):
        from database.conexion import obtener_conexion

        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            sql = (
                "SELECT p.id AS plantilla_id, p.nombre, p.version, p.categoria, c.fecha_compra "
                "FROM compras c "
                "INNER JOIN plantillas p ON p.id = c.plantilla_id "
                "LEFT JOIN opiniones o ON o.usuario_id = c.usuario_id AND o.plantilla_id = c.plantilla_id "
                "WHERE c.usuario_id = ? AND o.id IS NULL "
                "ORDER BY c.fecha_compra DESC, c.id DESC"
            )
            cursor.execute(sql, (usuario_id,))
            filas = cursor.fetchall()
            resultado = [
                {
                    "plantilla_id": fila["plantilla_id"],
                    "nombre": fila["nombre"],
                    "version": fila["version"],
                    "categoria": fila["categoria"],
                    "fecha_compra": fila["fecha_compra"],
                }
                for fila in filas
            ]
            return True, resultado
        except sqlite3.Error as error_bd:
            print(f"# Error al listar documentos pendientes de opinión: {error_bd}")
            return False, cls.ERROR_BD
        finally:
            if conexion:
                conexion.close()

    @classmethod
    def listar_por_documento(cls, plantilla_id):
        from database.conexion import obtener_conexion

        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            sql = (
                "SELECT calificacion, comentario, fecha_registro "
                "FROM opiniones "
                "WHERE plantilla_id = ? AND estado = 'Revisada' "
                "ORDER BY id DESC"
            )
            cursor.execute(sql, (plantilla_id,))
            filas = cursor.fetchall()
            resultado = [
                {
                    "calificacion": fila["calificacion"],
                    "comentario": fila["comentario"],
                    "fecha_registro": fila["fecha_registro"],
                }
                for fila in filas
            ]
            return True, resultado
        except sqlite3.Error as error_bd:
            print(f"# Error al listar opiniones del documento: {error_bd}")
            return False, cls.ERROR_BD
        finally:
            if conexion:
                conexion.close()

    @classmethod
    def listar_administrador(cls):
        from database.conexion import obtener_conexion

        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            # >>> INICIO ADENDO AJUSTES CU-10
            # ───────────────────────────────────────────────────────────
            # Elemento:           Consulta SQL en listar_administrador
            # Comentario técnico: Corrige el nombre de la columna del correo en usuarios (correo_electronico).
            # Función técnica:    Obtiene correo_electronico AS correo_autor para evitar OperationalError en SQLite.
            # Rol arquitectónico: Corrección de mapeo de columnas en la capa Modelo (CU-10).
            # Diccionario:
            #   - correo_electronico: nombre real de la columna de correo en la tabla usuarios.
            # ───────────────────────────────────────────────────────────
            sql = (
                "SELECT o.id, o.calificacion, o.comentario, o.fecha_registro, o.estado, "
                "u.correo_electronico AS correo_autor, p.id AS plantilla_id, p.nombre AS nombre_documento "
                "FROM opiniones o "
                "INNER JOIN usuarios u ON u.id = o.usuario_id "
                "INNER JOIN plantillas p ON p.id = o.plantilla_id "
                "ORDER BY o.id DESC"
            )
            # <<< FIN ADENDO AJUSTES CU-10
            cursor.execute(sql)
            filas = cursor.fetchall()
            resultado = [
                {
                    "id": fila["id"],
                    "calificacion": fila["calificacion"],
                    "comentario": fila["comentario"],
                    "fecha_registro": fila["fecha_registro"],
                    "estado": fila["estado"],
                    "correo_autor": fila["correo_autor"],
                    "plantilla_id": fila["plantilla_id"],
                    "nombre_documento": fila["nombre_documento"],
                }
                for fila in filas
            ]
            return True, resultado
        except sqlite3.Error as error_bd:
            print(f"# Error al listar opiniones para administrador: {error_bd}")
            return False, cls.ERROR_BD
        finally:
            if conexion:
                conexion.close()

    @classmethod
    def cambiar_estado(cls, opinion_id, nuevo_estado):
        from database.conexion import obtener_conexion

        if nuevo_estado not in cls.ESTADOS_VALIDOS:
            return False, "ESTADO_INVALIDO"

        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            cursor.execute(
                "UPDATE opiniones SET estado = ? WHERE id = ?",
                (nuevo_estado, opinion_id),
            )
            if cursor.rowcount == 0:
                return False, cls.NO_EXISTE
            conexion.commit()
            return True, None
        except sqlite3.Error as error_bd:
            print(f"# Error al cambiar estado de opinión: {error_bd}")
            return False, cls.ERROR_BD
        finally:
            if conexion:
                conexion.close()

    @classmethod
    def eliminar(cls, opinion_id):
        from database.conexion import obtener_conexion

        conexion = None
        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()
            cursor.execute("DELETE FROM opiniones WHERE id = ?", (opinion_id,))
            if cursor.rowcount == 0:
                return False, cls.NO_EXISTE
            conexion.commit()
            return True, None
        except sqlite3.Error as error_bd:
            print(f"# Error al eliminar opinión: {error_bd}")
            return False, cls.ERROR_BD
        finally:
            if conexion:
                conexion.close()
# <<< FIN ADENDO INCREMENTO 10
