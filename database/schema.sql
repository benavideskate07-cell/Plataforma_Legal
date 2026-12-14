-- ═══════════════════════════════════════════════════════════
-- ARCHIVO:    schema.sql
-- FUNCIÓN:    Script de creación de las tablas "usuarios" y "plantillas"
-- PROYECTO:   PMV Plataforma Legalis — SENA ADSO
-- VERSIÓN:    1.1 (Incremento 4 y comentarios en lenguaje sencillo)
-- ═══════════════════════════════════════════════════════════
--
-- ¿Qué hace este archivo?
-- Es el "plano" de la base de datos. Cuando la aplicación arranca, conexion.py
-- lee este archivo y ejecuta las órdenes que contiene para crear las tablas.
-- Como cada tabla usa IF NOT EXISTS, se puede ejecutar muchas veces sin error:
-- si la tabla ya existe, no se toca ni se borran sus datos.
--
-- Cuidado con esto:
-- IF NOT EXISTS solo evita crear una tabla que ya existe; NO la modifica. Si el archivo
-- plataforma_legal.db ya existe con una versión anterior de una tabla, los cambios que se
-- escriban aquí (una columna nueva, por ejemplo) no se aplican a esa tabla. Para que se
-- apliquen hay que migrar la tabla (cambiar su estructura conservando los datos) o borrar el
-- archivo .db y dejar que se cree de nuevo (en ese caso se pierden los datos guardados).
--
-- Palabras que se repiten en este archivo:
--   - SQL: lenguaje con el que se le piden cosas a una base de datos.
--   - tabla: como una hoja de Excel: tiene columnas (los datos) y filas (los registros).
--   - columna (campo): un dato de la tabla. Ejemplo: nombre_completo.
--   - fila (registro): un elemento guardado. Ejemplo: un usuario completo.
--   - tipo de dato: qué clase de dato guarda una columna (TEXT = texto, INTEGER = número entero).
--   - restricción: regla que la base de datos obliga a cumplir.
--   - Los comentarios en SQL empiezan con dos guiones (--). La base de datos los ignora.
-- ═══════════════════════════════════════════════════════════

-- ───────────────────────────────────────────────────────────
-- Elemento:           Sentencia de creación de la tabla "usuarios"
-- Comentario técnico: Crea la tabla "usuarios" si todavía no existe.
-- Función técnica:    Definir dónde y cómo se guardan los datos de las personas que usan el sistema (administradores y clientes).
-- Rol arquitectónico: Base de almacenamiento de los usuarios; es la tabla a la que apunta la tabla "plantillas".
-- Diccionario:
--   - CREATE TABLE: orden SQL que crea una tabla nueva.
--   - IF NOT EXISTS: "solo si no existe"; evita un error cuando la tabla ya fue creada antes.
--   - usuarios: nombre de la tabla.
--   - La lista de columnas va entre paréntesis y separada por comas.
--   - ( ) (paréntesis): agrupan lo que pertenece a una misma orden o definición.
--   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
--   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
--   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
--   - Administrador: usuario con permiso para gestionar el catálogo.
-- ───────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS usuarios (

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "id" de la tabla usuarios
    -- Comentario técnico: Número que identifica de forma única a cada usuario.
    -- Función técnica:    La base de datos lo pone sola y lo aumenta con cada usuario nuevo (1, 2, 3...); nunca se repite.
    -- Rol arquitectónico: Clave principal de la tabla.
    -- Diccionario:
    --   - INTEGER: tipo de dato número entero (sin decimales).
    --   - PRIMARY KEY: clave principal; identifica a cada fila como una cédula.
    --   - AUTOINCREMENT: la base de datos genera sola el siguiente número.
    --   - , (coma): separa esta definición de la siguiente.
    --   - id: nombre de la columna que se define en esta línea.
    --   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
    --   - clave principal: dato que identifica a cada elemento guardado sin repetirse.
    -- ───────────────────────────────────────────────────────────
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "nombre_completo" de la tabla usuarios
    -- Comentario técnico: Texto con el nombre completo del usuario.
    -- Función técnica:    Guardar el nombre con el que se identifica a la persona en el sistema. No se puede dejar vacío.
    -- Rol arquitectónico: Dato básico de identificación del usuario.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor; no se acepta "nada".
    --   - , (coma): separa esta definición de la siguiente.
    --   - nombre_completo: nombre de la columna que se define en esta línea.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    -- ───────────────────────────────────────────────────────────
    nombre_completo TEXT NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "correo_electronico" de la tabla usuarios
    -- Comentario técnico: Texto con el correo del usuario; es obligatorio y no se puede repetir.
    -- Función técnica:    Guardar el correo con el que el usuario ingresa y evitar dos cuentas con el mismo correo.
    -- Rol arquitectónico: Identificador del usuario para iniciar sesión.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - UNIQUE: no permite dos filas con el mismo valor en esta columna.
    --   - Observación: UNIQUE distingue mayúsculas de minúsculas ("ana@mail.com" y "ANA@MAIL.COM" serían dos correos distintos). Por eso las rutas de registro e ingreso pasan el correo a MAYÚSCULAS antes de usarlo.
    --   - , (coma): separa esta definición de la siguiente.
    --   - correo_electronico: nombre de la columna que se define en esta línea.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
    --   - registro: datos guardados de un solo elemento.
    --   - ruta de registro e ingreso: parte del programa que atiende los formularios de registro y de inicio de sesión.
    -- ───────────────────────────────────────────────────────────
    correo_electronico TEXT NOT NULL UNIQUE,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "contrasena_hash" de la tabla usuarios
    -- Comentario técnico: Texto con el hash de la contraseña; es obligatorio.
    -- Función técnica:    Guardar la contraseña de forma segura: la original nunca se guarda, y aun así se puede comprobar si una contraseña escrita es la correcta.
    -- Rol arquitectónico: Mecanismo de autenticación del sistema.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - hash: texto calculado a partir de la contraseña, del cual no se puede recuperar la original.
    --   - autenticación: comprobar que alguien es quien dice ser.
    --   - , (coma): separa esta definición de la siguiente.
    --   - contrasena_hash: nombre de la columna que se define en esta línea.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    -- ───────────────────────────────────────────────────────────
    contrasena_hash TEXT NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "rol" de la tabla usuarios
    -- Comentario técnico: Texto con el tipo de usuario; si no se indica, vale 'CLIENTE'.
    -- Función técnica:    Definir qué puede hacer el usuario: ADMINISTRADOR gestiona el catálogo y CLIENTE usa la plataforma.
    -- Rol arquitectónico: Control de permisos del sistema.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - DEFAULT 'CLIENTE': si al guardar no se envía un rol, la base de datos pone 'CLIENTE'.
    --   - permiso: lo que se le deja hacer a un usuario.
    --   - , (coma): separa esta definición de la siguiente.
    --   - rol: nombre de la columna que se define en esta línea.
    --   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - catálogo: conjunto de plantillas que el sistema administra y muestra.
    --   - Administrador: usuario con permiso para gestionar el catálogo.
    -- ───────────────────────────────────────────────────────────
    rol TEXT NOT NULL DEFAULT 'CLIENTE',

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "estado" de la tabla usuarios
    -- Comentario técnico: Texto con la situación del usuario; si no se indica, vale 'ACTIVO'.
    -- Función técnica:    Permitir desactivar a un usuario sin borrarlo de la base de datos.
    -- Rol arquitectónico: Control de disponibilidad del usuario.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - DEFAULT 'ACTIVO': si al guardar no se envía un estado, la base de datos pone 'ACTIVO'.
    --   - ACTIVO: el usuario puede ingresar al sistema.
    --   - , (coma): separa esta definición de la siguiente.
    --   - estado: nombre de la columna que se define en esta línea.
    --   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    -- ───────────────────────────────────────────────────────────
    estado TEXT NOT NULL DEFAULT 'ACTIVO',

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "aceptacion_terminos" de la tabla usuarios
    -- Comentario técnico: Número que indica si el usuario aceptó los términos y condiciones: 0 = no, 1 = sí; es obligatorio.
    -- Función técnica:    Dejar constancia de que el usuario aceptó las condiciones antes de usar el sistema. El Modelo Usuario guarda 1 al registrar.
    -- Rol arquitectónico: Control de cumplimiento legal.
    -- Diccionario:
    --   - INTEGER: tipo de dato número entero.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - 0 / 1: forma de guardar "no" y "sí" con números.
    --   - Observación: esta es la última columna; por eso no lleva coma al final.
    --   - aceptacion_terminos: nombre de la columna que se define en esta línea.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
    -- ───────────────────────────────────────────────────────────
    aceptacion_terminos INTEGER NOT NULL

-- ───────────────────────────────────────────────────────────
-- Elemento:           Cierre de la sentencia de creación de la tabla "usuarios"
-- Comentario técnico: El paréntesis ")" cierra la lista de columnas y el punto y coma ";" termina la orden.
-- Función técnica:    Indicarle a la base de datos que la definición de la tabla ya terminó.
-- Rol arquitectónico: Delimitador de la estructura de la tabla.
-- Diccionario:
--   - ): cierra la lista de columnas.
--   - ;: marca el final de una orden SQL; sin él, la base de datos no sabe dónde termina.
--   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
--   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
--   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
--   - columna: cada encabezado de un cuadro de información, como nombre o precio.
-- ───────────────────────────────────────────────────────────
);

-- >>> INICIO ADENDO INCREMENTO 4 — CU-04 Gestionar catálogo

-- ───────────────────────────────────────────────────────────
-- Elemento:           Sentencia de creación de la tabla "plantillas"
-- Comentario técnico: Crea la tabla "plantillas" si todavía no existe.
-- Función técnica:    Definir dónde y cómo se guardan las plantillas jurídicas del catálogo y sus datos.
-- Rol arquitectónico: Base de almacenamiento del catálogo de productos (plantillas Word) que se ofrecen en el sistema.
-- Diccionario:
--   - CREATE TABLE IF NOT EXISTS: crea la tabla solo si no existe.
--   - plantillas: nombre de la tabla.
--   - Observación: esta tabla se relaciona con la tabla "usuarios" por la columna registrado_por.
--   - ( ) (paréntesis): agrupan lo que pertenece a una misma orden o definición.
--   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
--   - columna: cada encabezado de un cuadro de información, como nombre o precio.
--   - catálogo: conjunto de plantillas que el sistema administra y muestra.
-- ───────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS plantillas (

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "id" de la tabla plantillas
    -- Comentario técnico: Número que identifica de forma única a cada plantilla.
    -- Función técnica:    La base de datos lo pone sola y lo aumenta con cada plantilla nueva; sirve para buscar, editar y cambiar el estado.
    -- Rol arquitectónico: Clave principal de la tabla.
    -- Diccionario:
    --   - INTEGER: tipo de dato número entero.
    --   - PRIMARY KEY: clave principal; identifica a cada fila como una cédula.
    --   - AUTOINCREMENT: la base de datos genera sola el siguiente número.
    --   - , (coma): separa esta definición de la siguiente.
    --   - id: nombre de la columna que se define en esta línea.
    --   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
    --   - clave principal: dato que identifica a cada elemento guardado sin repetirse.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    -- ───────────────────────────────────────────────────────────
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "nombre" de la tabla plantillas
    -- Comentario técnico: Texto con el nombre comercial de la plantilla; es obligatorio.
    -- Función técnica:    Guardar el nombre con el que se identifica y se busca el documento jurídico en el catálogo.
    -- Rol arquitectónico: Dato principal que ve el usuario; forma parte del par único (nombre, versión).
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - , (coma): separa esta definición de la siguiente.
    --   - nombre: nombre de la columna que se define en esta línea.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - catálogo: conjunto de plantillas que el sistema administra y muestra.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    -- ───────────────────────────────────────────────────────────
    nombre TEXT NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "version" de la tabla plantillas
    -- Comentario técnico: Texto con la versión del documento legal, por ejemplo '1.0'; es obligatorio.
    -- Función técnica:    Diferenciar las revisiones de una misma plantilla.
    -- Rol arquitectónico: Dato de versionamiento; forma parte del par único (nombre, versión).
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - versionamiento: llevar el control de las ediciones de un documento.
    --   - Observación: el formato número.número (como 1.0) lo revisa el Modelo Plantilla, no la base de datos.
    --   - , (coma): separa esta definición de la siguiente.
    --   - version: nombre de la columna que se define en esta línea.
    --   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    -- ───────────────────────────────────────────────────────────
    version TEXT NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "descripcion" de la tabla plantillas
    -- Comentario técnico: Texto que explica el contenido y el uso de la plantilla; es obligatorio.
    -- Función técnica:    Informar al cliente para qué sirve el documento antes de comprarlo.
    -- Rol arquitectónico: Dato descriptivo y comercial que se muestra en la pantalla.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - Observación: el largo permitido (20 a 500 caracteres) lo revisa el Modelo Plantilla.
    --   - , (coma): separa esta definición de la siguiente.
    --   - descripcion: nombre de la columna que se define en esta línea.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    -- ───────────────────────────────────────────────────────────
    descripcion TEXT NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "categoria" de la tabla plantillas
    -- Comentario técnico: Texto con el área jurídica de la plantilla; es obligatorio.
    -- Función técnica:    Clasificar las plantillas para filtrar el catálogo. Las opciones son: Salud, Educación, Laboral, Pensión, Derecho de petición y Habeas data.
    -- Rol arquitectónico: Dato de clasificación del catálogo.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - Observación: la base de datos no revisa que sea una de las seis opciones; eso lo hace el Modelo Plantilla en el servidor.
    --   - , (coma): separa esta definición de la siguiente.
    --   - categoria: nombre de la columna que se define en esta línea.
    --   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
    --   - catálogo: conjunto de plantillas que el sistema administra y muestra.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    --   - servidor: computador donde corre el sistema.
    -- ───────────────────────────────────────────────────────────
    categoria TEXT NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "precio" de la tabla plantillas
    -- Comentario técnico: Número entero con el valor de la plantilla en pesos colombianos; es obligatorio y sin decimales.
    -- Función técnica:    Guardar cuánto cuesta la plantilla.
    -- Rol arquitectónico: Dato económico del producto.
    -- Diccionario:
    --   - INTEGER: tipo de dato número entero.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - Observación: que sea mayor que 0 y no pase de 1.000.000 lo revisa el Modelo Plantilla.
    --   - , (coma): separa esta definición de la siguiente.
    --   - precio: nombre de la columna que se define en esta línea.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    -- ───────────────────────────────────────────────────────────
    precio INTEGER NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "estado" de la tabla plantillas
    -- Comentario técnico: Texto con la condición de la plantilla: ACTIVO o INACTIVO; es obligatorio y no tiene valor por defecto.
    -- Función técnica:    Indicar si la plantilla está disponible. El Administrador debe elegirlo siempre de forma explícita.
    -- Rol arquitectónico: Dato del ciclo de vida de la plantilla en el catálogo.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - valor por defecto: dato que la base de datos pondría sola; aquí no hay, a propósito.
    --   - ciclo de vida: las etapas por las que pasa algo; aquí, disponible o no disponible.
    --   - , (coma): separa esta definición de la siguiente.
    --   - estado: nombre de la columna que se define en esta línea.
    --   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - catálogo: conjunto de plantillas que el sistema administra y muestra.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    --   - Administrador: usuario con permiso para gestionar el catálogo.
    -- ───────────────────────────────────────────────────────────
    estado TEXT NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "archivo_word" de la tabla plantillas
    -- Comentario técnico: Texto con el nombre del archivo Word (.docx) guardado en el almacén privado; es obligatorio.
    -- Función técnica:    Guardar la referencia al documento Word; su entrega a quien compre se define en un incremento posterior. El archivo no está en la base de datos, solo su nombre.
    -- Rol arquitectónico: Vínculo entre el registro y el archivo guardado en el disco del servidor.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - almacén privado: carpeta que el navegador no puede abrir directamente.
    --   - servidor: computador donde corre el sistema.
    --   - , (coma): separa esta definición de la siguiente.
    --   - archivo_word: nombre de la columna que se define en esta línea.
    --   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - registro: datos guardados de un solo elemento.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    --   - navegador: programa para ver páginas web, como Chrome o Edge.
    --   - incremento: entrega parcial del proyecto que agrega una parte que funciona.
    -- ───────────────────────────────────────────────────────────
    archivo_word TEXT NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "portada" de la tabla plantillas
    -- Comentario técnico: Texto con el nombre de la imagen de portada guardada en la carpeta pública static; es obligatorio.
    -- Función técnica:    Guardar la referencia a la imagen que se ve en el catálogo.
    -- Rol arquitectónico: Vínculo con la imagen visible para los clientes.
    -- Diccionario:
    --   - TEXT: tipo de dato texto.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - static: carpeta de Flask para archivos que el navegador puede pedir directamente, como imágenes.
    --   - portada: imagen que funciona como carátula de la plantilla.
    --   - , (coma): separa esta definición de la siguiente.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - catálogo: conjunto de plantillas que el sistema administra y muestra.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    --   - navegador: programa para ver páginas web, como Chrome o Edge.
    --   - Flask: herramienta de Python para construir páginas y aplicaciones web.
    -- ───────────────────────────────────────────────────────────
    portada TEXT NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "fecha_registro" de la tabla plantillas
    -- Comentario técnico: Texto con la fecha y hora en que se registró la plantilla; la base de datos la pone sola.
    -- Función técnica:    Dejar constancia de cuándo se creó cada plantilla y ordenar el catálogo de la más nueva a la más antigua.
    -- Rol arquitectónico: Dato de auditoría: permite saber cuándo se hizo cada registro.
    -- Diccionario:
    --   - TEXT: tipo de dato texto; en esta tabla la fecha se guarda como texto, por ejemplo '2026-03-15 10:20:00'.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - DEFAULT: valor que la base de datos pone sola si no se envía uno.
    --   - datetime('now','localtime'): función de SQLite que entrega la fecha y la hora actuales del computador.
    --   - auditoría: dejar registro de lo que pasó y cuándo.
    --   - , (coma): separa esta definición de la siguiente.
    --   - ( ) (paréntesis): agrupan lo que pertenece a una misma orden o definición.
    --   - fecha_registro: nombre de la columna que se define en esta línea.
    --   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
    --   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - registro: datos guardados de un solo elemento.
    --   - catálogo: conjunto de plantillas que el sistema administra y muestra.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    -- ───────────────────────────────────────────────────────────
    fecha_registro TEXT NOT NULL DEFAULT (datetime('now','localtime')),

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Columna "registrado_por" de la tabla plantillas
    -- Comentario técnico: Número con el id del usuario Administrador que creó la plantilla; es obligatorio.
    -- Función técnica:    Saber quién registró cada plantilla.
    -- Rol arquitectónico: Dato de trazabilidad; se enlaza con la tabla usuarios mediante la clave foránea de más abajo.
    -- Diccionario:
    --   - INTEGER: tipo de dato número entero.
    --   - NOT NULL: obliga a que la columna tenga siempre un valor.
    --   - trazabilidad: poder rastrear quién hizo qué.
    --   - , (coma): separa esta definición de la siguiente.
    --   - registrado_por: nombre de la columna que se define en esta línea.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - clave foránea: dato que apunta a un elemento guardado en otro cuadro de información.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    --   - Administrador: usuario con permiso para gestionar el catálogo.
    -- ───────────────────────────────────────────────────────────
    registrado_por INTEGER NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Restricción UNIQUE (nombre COLLATE NOCASE, version COLLATE NOCASE)
    -- Comentario técnico: Regla de la tabla que impide repetir la combinación de nombre y versión, sin distinguir mayúsculas de minúsculas.
    -- Función técnica:    Evitar que existan dos plantillas con el mismo nombre y la misma versión. Es la segunda barrera: la primera la hace el Modelo antes de guardar.
    -- Rol arquitectónico: Regla de integridad: protege los datos aunque el programa falle.
    -- Diccionario:
    --   - UNIQUE: no permite dos filas con el mismo valor (aquí, con el mismo par nombre y versión).
    --   - COLLATE NOCASE: forma de comparar textos sin distinguir mayúsculas de minúsculas en letras sin tilde. "Contrato" y "CONTRATO" cuentan como iguales.
    --   - Alcance de NOCASE: solo iguala mayúsculas y minúsculas en las letras de la A a la Z sin tilde.
    --   - Letras con tilde y ñ: "á" y "Á" se consideran distintas, como exige la regla de negocio RN46; "ñ" y "Ñ" también.
    --   - integridad: que los datos sean coherentes y no se contradigan.
    --   - , (coma): separa esta definición de la siguiente.
    --   - ( ) (paréntesis): agrupan lo que pertenece a una misma orden o definición.
    --   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
    --   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
    --   - restricción: regla que el sistema que guarda la información obliga a cumplir.
    --   - Modelo: parte del programa que maneja los datos y las reglas del negocio.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    --   - RN46: regla de negocio (norma que el sistema debe cumplir) número 46. La combinación Nombre + Versión no puede repetirse entre plantillas. No se distinguen mayúsculas de minúsculas en letras sin tilde; en letras con tilde sí se distinguen: "Educación" y "EDUCACIÓN" se consideran diferentes. Se ignoran los espacios al inicio y al final. El mismo nombre con otra versión es válido.
    -- ───────────────────────────────────────────────────────────
    UNIQUE (nombre COLLATE NOCASE, version COLLATE NOCASE),

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           Restricción FOREIGN KEY (registrado_por) REFERENCES usuarios(id)
    -- Comentario técnico: Regla que obliga a que registrado_por sea el id de un usuario que sí existe en la tabla usuarios.
    -- Función técnica:    Impedir plantillas "huérfanas", registradas por un usuario que no existe.
    -- Rol arquitectónico: Integridad referencial entre el catálogo y los usuarios.
    -- Diccionario:
    --   - FOREIGN KEY (clave foránea): columna que apunta a una fila de otra tabla.
    --   - REFERENCES usuarios(id): indica a qué tabla y a qué columna apunta.
    --   - integridad referencial: regla que impide apuntar a algo que no existe.
    --   - Observación: SQLite solo cumple esta regla si la conexión ejecuta PRAGMA foreign_keys = ON, y conexion.py lo hace cada vez que abre una conexión.
    --   - Esta es la última definición de la tabla; por eso no lleva coma al final.
    --   - ( ) (paréntesis): agrupan lo que pertenece a una misma orden o definición.
    --   - SQLite: programa pequeño que guarda información organizada dentro de un solo archivo.
    --   - columna: cada encabezado de un cuadro de información, como nombre o precio.
    --   - fila: renglón de un cuadro de información; reúne los datos de un solo elemento.
    --   - restricción: regla que el sistema que guarda la información obliga a cumplir.
    --   - catálogo: conjunto de plantillas que el sistema administra y muestra.
    --   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
    --   - conexión: canal abierto para comunicarse con el lugar donde se guarda la información.
    -- ───────────────────────────────────────────────────────────
    FOREIGN KEY (registrado_por) REFERENCES usuarios(id)

-- ───────────────────────────────────────────────────────────
-- Elemento:           Cierre de la sentencia de creación de la tabla "plantillas"
-- Comentario técnico: El paréntesis ")" cierra la lista de columnas y restricciones, y el punto y coma ";" termina la orden.
-- Función técnica:    Indicarle a la base de datos que la definición de la tabla ya terminó.
-- Rol arquitectónico: Delimitador de la estructura de la tabla.
-- Diccionario:
--   - ): cierra la lista de columnas y restricciones.
--   - ;: marca el final de una orden SQL.
--   - SQL: lenguaje con el que se le piden cosas al sistema que guarda la información.
--   - base de datos: lugar organizado, como un archivador, donde se guarda la información.
--   - tabla: cuadro de información organizado en renglones y encabezados, como una hoja de cálculo.
--   - columna: cada encabezado de un cuadro de información, como nombre o precio.
--   - restricción: regla que el sistema que guarda la información obliga a cumplir.
--   - plantilla: documento legal que se ofrece en el catálogo, con sus datos, su archivo Word y su portada.
-- ───────────────────────────────────────────────────────────
);

-- <<< FIN ADENDO INCREMENTO 4


-- # >>> INICIO ADENDO INCREMENTO CU-07
-- ───────────────────────────────────────────────────────────
-- Elemento:           CREATE TABLE IF NOT EXISTS compras
-- Comentario técnico: Crea la tabla compras si todavía no existe en la base de datos SQLite.
-- Función técnica:    Almacena el registro de cada compra realizada por un usuario sobre una plantilla legal.
-- Rol arquitectónico: Entidad transaccional del Incremento CU-07 (Comprar documento) en la capa de datos.
-- Diccionario:
--   - CREATE TABLE IF NOT EXISTS: orden SQL que crea una tabla únicamente si no existe previamente.
--   - compras: nombre de la tabla que guarda las compras de plantillas.
-- ───────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS compras (

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           id INTEGER PRIMARY KEY AUTOINCREMENT
    -- Comentario técnico: Columna identificadora única de cada compra registrada.
    -- Función técnica:    Asigna automáticamente un número entero consecutivo como clave primaria.
    -- Rol arquitectónico: Clave primaria de la tabla compras.
    -- Diccionario:
    --   - PRIMARY KEY: clave principal que identifica de forma única cada fila.
    --   - AUTOINCREMENT: SQLite genera el siguiente número entero de manera automática.
    -- ───────────────────────────────────────────────────────────
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           usuario_id INTEGER NOT NULL
    -- Comentario técnico: Guarda el identificador del usuario que realiza la compra.
    -- Función técnica:    Relaciona cada compra con una fila existente en la tabla usuarios.
    -- Rol arquitectónico: Clave foránea hacia usuarios(id) en el modelo relacional.
    -- Diccionario:
    --   - INTEGER: tipo de dato numérico entero.
    --   - NOT NULL: prohíbe dejar este campo vacío.
    -- ───────────────────────────────────────────────────────────
    usuario_id INTEGER NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           plantilla_id INTEGER NOT NULL
    -- Comentario técnico: Guarda el identificador de la plantilla adquirida en la compra.
    -- Función técnica:    Relaciona cada compra con una fila existente en la tabla plantillas.
    -- Rol arquitectónico: Clave foránea hacia plantillas(id) en el modelo relacional.
    -- Diccionario:
    --   - INTEGER: tipo de dato numérico entero.
    --   - NOT NULL: prohíbe dejar este campo vacío.
    -- ───────────────────────────────────────────────────────────
    plantilla_id INTEGER NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           precio_pagado REAL NOT NULL
    -- Comentario técnico: Registra el valor monetario pagado por la plantilla en el momento de la compra.
    -- Función técnica:    Conserva el precio histórico de la transacción como número decimal.
    -- Rol arquitectónico: Dato financiero de respaldo en la tabla compras.
    -- Diccionario:
    --   - REAL: tipo de dato numérico con decimales en SQLite.
    -- ───────────────────────────────────────────────────────────
    precio_pagado REAL NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           fecha_compra TEXT DEFAULT (datetime('now','localtime'))
    -- Comentario técnico: Guarda la fecha y hora exacta en que se registró la compra.
    -- Función técnica:    Asigna automáticamente la fecha y hora local del servidor si no se envía manualmente.
    -- Rol arquitectónico: Dato de trazabilidad temporal de la compra.
    -- Diccionario:
    --   - TEXT: tipo de dato para cadenas de texto.
    --   - DEFAULT (datetime('now','localtime')): valor predeterminado generado por SQLite con la hora local actual.
    -- ───────────────────────────────────────────────────────────
    fecha_compra TEXT DEFAULT (datetime('now','localtime')),

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
    -- Comentario técnico: Declara la clave foránea que enlaza usuario_id con la tabla usuarios.
    -- Función técnica:    Impide registrar una compra para un usuario que no existe en usuarios(id).
    -- Rol arquitectónico: Integridad referencial entre compras y usuarios.
    -- Diccionario:
    --   - FOREIGN KEY: restricción que exige que el valor exista en la tabla referenciada.
    -- ───────────────────────────────────────────────────────────
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           FOREIGN KEY (plantilla_id) REFERENCES plantillas(id)
    -- Comentario técnico: Declara la clave foránea que enlaza plantilla_id con la tabla plantillas.
    -- Función técnica:    Impide registrar una compra para una plantilla que no existe en plantillas(id).
    -- Rol arquitectónico: Integridad referencial entre compras y plantillas.
    -- Diccionario:
    --   - REFERENCES: indica la tabla y columna destino de la clave foránea.
    -- ───────────────────────────────────────────────────────────
    FOREIGN KEY (plantilla_id) REFERENCES plantillas(id),

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           UNIQUE(usuario_id, plantilla_id)
    -- Comentario técnico: Restricción compuesta que impide duplicar el par usuario_id y plantilla_id.
    -- Función técnica:    Evita que un mismo usuario compre dos veces la misma plantilla, permitiendo adquirir otras diferentes.
    -- Rol arquitectónico: Regla de unicidad de negocio en la capa de datos (CU-07).
    -- Diccionario:
    --   - UNIQUE(col1, col2): restricción compuesta que prohíbe repetir la misma combinación de valores.
    -- ───────────────────────────────────────────────────────────
    UNIQUE(usuario_id, plantilla_id)
);
-- # <<< FIN ADENDO INCREMENTO CU-07

-- >>> INICIO ADENDO INCREMENTO CU-08
-- ───────────────────────────────────────────────────────────
-- Elemento:           CREATE TABLE IF NOT EXISTS intentos_compra
-- Comentario técnico: Crea la tabla independiente para almacenar los intentos de compra no exitosos.
-- Función técnica:    Separa los estados fallidos (NO_APROBADO y EXCEPCION) de la tabla compras sin afectar su restricción UNIQUE.
-- Rol arquitectónico: Persistencia de trazabilidad de intentos fallidos en el Incremento CU-08.
-- Diccionario:
--   - intentos_compra: tabla que registra cada intento de compra rechazado o con excepción del sistema.
-- ───────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS intentos_compra (

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           id INTEGER PRIMARY KEY AUTOINCREMENT
    -- Comentario técnico: Columna identificadora única de cada intento de compra fallido.
    -- Función técnica:    Asigna automáticamente un número entero consecutivo como clave primaria.
    -- Rol arquitectónico: Clave primaria de la tabla intentos_compra.
    -- Diccionario:
    --   - PRIMARY KEY: clave principal que identifica de forma única cada fila.
    -- ───────────────────────────────────────────────────────────
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           usuario_id INTEGER NOT NULL
    -- Comentario técnico: Guarda el identificador del usuario que realizó el intento de compra.
    -- Función técnica:    Relaciona cada intento con una fila existente en la tabla usuarios.
    -- Rol arquitectónico: Clave foránea hacia usuarios(id) en el modelo relacional.
    -- Diccionario:
    --   - usuario_id: identificador del cliente autenticado que ejecutó la simulación.
    -- ───────────────────────────────────────────────────────────
    usuario_id INTEGER NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           plantilla_id INTEGER NOT NULL
    -- Comentario técnico: Guarda el identificador de la plantilla sobre la que se intentó la compra.
    -- Función técnica:    Relaciona cada intento con una fila existente en la tabla plantillas.
    -- Rol arquitectónico: Clave foránea hacia plantillas(id) en el modelo relacional.
    -- Diccionario:
    --   - plantilla_id: identificador de la plantilla consultada.
    -- ───────────────────────────────────────────────────────────
    plantilla_id INTEGER NOT NULL,

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           estado TEXT NOT NULL CHECK (estado IN ('NO_APROBADO', 'EXCEPCION'))
    -- Comentario técnico: Restringe el estado del intento exclusivamente a los valores no exitosos permitidos.
    -- Función técnica:    Garantiza integridad de dominio entre NO_APROBADO (No procesado) y EXCEPCION (Excepción del sistema).
    -- Rol arquitectónico: Regla de integridad de dominio en la capa de datos (CU-08).
    -- Diccionario:
    --   - CHECK: restricción SQL que valida que el valor insertado pertenezca al conjunto permitido.
    --   - NO_APROBADO: estado técnico correspondiente a «No procesado».
    --   - EXCEPCION: estado técnico correspondiente a «Excepción del sistema».
    -- ───────────────────────────────────────────────────────────
    estado TEXT NOT NULL CHECK (estado IN ('NO_APROBADO', 'EXCEPCION')),

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           fecha_intento TEXT DEFAULT (datetime('now','localtime'))
    -- Comentario técnico: Registra la fecha y hora local en que ocurrió el intento fallido.
    -- Función técnica:    Asigna automáticamente la marca temporal con el mismo formato utilizado en compras.
    -- Rol arquitectónico: Dato de trazabilidad temporal para ordenamiento en el Panel del Cliente.
    -- Diccionario:
    --   - fecha_intento: fecha y hora del intento de compra.
    -- ───────────────────────────────────────────────────────────
    fecha_intento TEXT DEFAULT (datetime('now','localtime')),

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
    -- Comentario técnico: Declara la clave foránea que enlaza usuario_id con la tabla usuarios.
    -- Función técnica:    Impide registrar intentos para un usuario inexistente.
    -- Rol arquitectónico: Integridad referencial entre intentos_compra y usuarios.
    -- Diccionario:
    --   - FOREIGN KEY: restricción que exige existencia previa en la tabla padre.
    -- ───────────────────────────────────────────────────────────
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),

    -- ───────────────────────────────────────────────────────────
    -- Elemento:           FOREIGN KEY (plantilla_id) REFERENCES plantillas(id)
    -- Comentario técnico: Declara la clave foránea que enlaza plantilla_id con la tabla plantillas.
    -- Función técnica:    Impide registrar intentos para una plantilla inexistente.
    -- Rol arquitectónico: Integridad referencial entre intentos_compra y plantillas.
    -- Diccionario:
    --   - REFERENCES: indica la tabla y columna destino de la clave foránea.
    -- ───────────────────────────────────────────────────────────
    FOREIGN KEY (plantilla_id) REFERENCES plantillas(id)
);
-- <<< FIN ADENDO INCREMENTO CU-08


-- # >>> INICIO ADENDO INCREMENTO 10
-- ───────────────────────────────────────────────────────────
-- Elemento:           CREATE TABLE IF NOT EXISTS opiniones
-- Comentario técnico: Crea la tabla opiniones si todavía no existe en la base de datos SQLite.
-- Función técnica:    Almacena las valoraciones y comentarios de los clientes sobre plantillas adquiridas.
-- Rol arquitectónico: Entidad de opiniones del Incremento CU-10 en la capa de datos.
-- Diccionario:
--   - CREATE TABLE IF NOT EXISTS: orden SQL que crea la tabla únicamente si no existe previamente.
-- ───────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS opiniones (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id INTEGER NOT NULL,
    plantilla_id INTEGER NOT NULL,
    calificacion INTEGER NOT NULL CHECK(calificacion BETWEEN 1 AND 5),
    comentario TEXT NOT NULL,
    fecha_registro TEXT NOT NULL DEFAULT (datetime('now','localtime')),
    estado TEXT NOT NULL DEFAULT 'No revisada',
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    FOREIGN KEY (plantilla_id) REFERENCES plantillas(id),
    UNIQUE(usuario_id, plantilla_id)
);
-- # <<< FIN ADENDO INCREMENTO 10
