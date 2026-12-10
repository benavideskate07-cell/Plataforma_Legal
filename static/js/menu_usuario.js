// =====================================================
// ARCHIVO: menu_usuario.js
// FUNCION: Abrir y cerrar el menu despegable del
//          icono de usuario autenticado -CU-02
// =====================================================

// document: Objeto global del navegador que representa el documento
//           HTML actual y proporciona acceso a su estructura DOM
//
// addEventListener(): Metodo utilizado para registrar un controlador
//                     de eventos que sera ejecutdo cuando ocurra
//                     un evento determinado
//
// 'DOMContentLoaded': Evento que se dispara cuando el navegador ha
//                     terminado de procesar el codigo HTML y el DOM
//                     ya se encuentra completamente construido
//                     No espera necesariamente la carfa de imagenes
//                     u otros recursos externos
//
// function(): Funcion anonimma que actua como callback del evento
//             El codigo contenido dentro de esta funcion se ejecutara
//             cuando ocurra el evento 'DOMContentLoaded'.
//
// La instruccion registra un controlador para ejecutar el codigo
// del archivo unicamente cuando los elementos HTML necesarios ya
// esten disponibles en el DOM
document.addEventListener('DOMContentLoaded', function () {

    // const: Palabra reservada de JavaScript utilizada para declarar
    //        una constante cuyo valor no puede ser reasignado
    //
    // boton: Nombre de la constante que almacenera la referencia al 
    //        elemento HTML correspondiente al boton que controla el
    //        menu despegable del usuario
    //
    // document: Objeto f¿global del navegador que representa el documento
    //           HTML actual y permite acceder a los elementos del DOM
    //
    // getElementById(): Metodo del objeto document que busca y devuelve
    //                   el elemento cuyo atributo "id" coincide
    //                   exactamente con el valor del proporcionado
    //
    // 'boton-menu-usuario': Identificador HTML utilizado para localizar
    //                       el boton del menu del usuario
    //
    // La instruccion buca en el DOM el elemento cuyo id es
    // "boton-menu-usuario" y almacena su referencia en la constante
    // "boton" para poder utilizarla posteriormente en JavaScript
    const boton = document.getElementById('boton-menu-usuario');

    // const: Palabra reservada de JavaScript utilizada para declara
    //        una constante cuyo valor no puede ser reasignado
    //
    // menu: Nombre de la constante que almacenara la referencia al
    //       elemento HTML que contiene el menu despegable del usuario
    //
    // document: Objeto global del navegador que representa el documennto
    //           HTML actual y permite acceder a los elementos del DOM
    //
    // getElementById(): Metodo del objeto document que busca y devuelve
    //                   el elemento cuyo atributo "id" coincide
    //                   exactamente con el valor proporcionado
    //
    // 'menu-despegable-usuario': Identificador HTML utilizado para
    //                            localizar el contenedor que contiene
    //                            las opcione del menu del usuario
    //
    // La instruccion busca en el DOM el elemento cuyo id es
    // "menu-depegable-usuario" y almacena su referencia en la
    // constante "menu" para poder manipularlo posteriormente mediante JavaScript
    const menu = document.getElementById('menu-desplegable-usuario');

    // Si no hay sesion activa, estos elementos no existen en el HTML 
    //(ver el {% else %} del Momento 4)- sin esta verificacion,
    // el script fallaria en cualquier pagina sin sesion

    // if: Estructura condicional de JavaScript utilizada para
    //     ejecutar una e¿instruccion unicamente cuando la condicion
    //     evauada resulta verdadera
    //
    // !: Operador logico NOT que invierte el valor booleano de una expresion
    // !boton: Se evalua como true cuando la variable "boton"mp
    //         contiene una refernecia valida a un elemento del DOM
    //
    // ||: Operador logico QR que devuelve true cuando al menos una
    //     de las condiciones evaluadas es verdadera
    //
    // !menu: Se evalua como true cuando la variable "menu" no 
    //        contiene una referencia valida a un elemento del DOM
    //
    // return: Palabra reservada de JavaScript utilizada para finalizar
    //         inmeidatamente la ejecucion de la funcion actual
    // En este caso, "return" no devuelve un valor; simplemente
    // irrumpe la ejecucion de la funcion
    //
    // La instruccion comprueba si no existe el bton, no existe el
    // menu, o no existen ambos elementos. Si cualquiera de las dos
    // referencias no esta disponible, la funcion termina im¿nmediatamente
    // sin ejecutar el codigo posterior
    if (!boton || !menu) return;

    // AL hacer clic en el icono, alterna la clase 'abierto'
    // boton: Referencia al elemento HTML que representa el boton
    //        utilizado para abrir o cerrar el menu del usuario
    //
    // addEventListener(): Metodo de JavaScript utilizado para registrar
    //                     una funcion que sera ejecutada cuando ocurra
    //                     un evento sobre el elemento
    //
    // 'click': Nombre del evento que se produce cuando el usuario
    //          hace clic sobre el boton
    //
    // function(evento): Funcion callback que sera ejecutada cuando
    //                   ocurra el evento "click"
    // evento: Parametro que recibe el objeto Event generado por el
    //         navegador y que contiene la informacion del evento
    //
    // La instruccion registra un controlador de eventos para ejecutar
    // una serie de acciones cada vez que el ususraio hace clic sobre
    // el boton del menu
    boton.addEventListener('click', function(evento) {

        // evento: Objeto Event correspondiente al clic realizado sobre el boton
        //
        // stopPropagation(): Metodo del objeto Event que detiene la
        //                    propagacion del evento hacia otros elementos
        //                    que sencuentren en niveles superiores del DOM
        //
        // La isntruccion evita que el evento "clic" continue propagandose
        // al documento y active otros controladores asociados al mismo evento
        evento.stopPropagation();

        // menu: Referencia al elemento HTML que continue el menu desplegable
        //
        // classList: Propiedad que proporciona acceso a la lista de
        //            clases CSS asociadas al elemento
        //
        // toggle(): Metodo de classList que agrega la clase indicada si
        //           no existe y la elimina si ya existe
        //
        // 'abierto': Clase CSS utilizada para representar el estado visible
        //            del menu
        //
        // La instruccion alterna el estado de la clase "Abierto":
        // - Si no existe, la agrega y el menu se muestra
        // - Si existe, la elimina y el meno se coulta
        menu.classList.toggle('abierto');
    });

    // Al hacer clic en cualquier otro lugar de la pagina, cierra el menu
    // document: Objeto global del navegador que representa el
    //           documento HTML actual
    //
    // addEventListener(): Metodo utilizado para registrar un
    //                     controlador de eventos sobre el documento
    //
    // 'click': Evento que se dispara cuando el usuario realiza un
    //          clic sobre un elemento de la pagina
    //
    // function(): Funcion anonima que sera ejecutada cada vez que
    //             se produzca un evento "click" en el documento
    //
    // La instruccion registra un controlador global que detecta
    // cualquier clic realizado fuera del boton del menu
    document.addEventListener('click', function() {

        // menu: Referncia al elemento HTML que contiene el menu
        //       despegable del usuario
        //
        // classList: Propiedad que proporciona acceso a las clases CSS
        //            asociadas al elemento
        //
        // remove(): Metodo de classList que elimina una clase especifica
        //           del elemento
        //
        // 'abierto': Clase CSS utilizada para representar el estado
        //            visible del menu
        //
        // La instruccion elimina la clase "abierto" del menu
        // Al eliminarla, el selector CSS
        //
        // .menu-despegable.abierto
        //
        // deja de coincidir con el elemento y vuelve a aplicarse:
        //
        // .menu-depegable.abierto {
        //      display:none;
        // }
        //
        // Por tanto, el menu vuelve a ocultarse
        menu.classList.remove('abierto');
    });
});


// >>> INICIO ADENDO AJUSTES GENERALES — menú hamburguesa móvil
// ───────────────────────────────────────────────────────────
// Elemento:           Controlador del botón hamburguesa móvil (#boton-menu-movil)
// Comentario técnico: Permite abrir y cerrar el menú de navegación en dispositivos móviles, cerrándolo al pulsar fuera, al presionar Escape o al redimensionar a escritorio.
// Función técnica:    Alterna la clase 'menu-abierto' en .contenedor-navegacion y actualiza aria-expanded.
// Rol arquitectónico: Interacción de interfaz en la capa Vista (JavaScript vanilla, sin librerías externas).
// Diccionario:
//   - aria-expanded: atributo de accesibilidad que indica si el menú desplegable está abierto (true) o cerrado (false).
// ───────────────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', function () {
    const botonMenuMovil = document.getElementById('boton-menu-movil');
    const contenedorNav = document.getElementById('navegacion-principal');

    if (!botonMenuMovil || !contenedorNav) {
        return;
    }

    function cerrarMenuMovil() {
        contenedorNav.classList.remove('menu-abierto');
        botonMenuMovil.setAttribute('aria-expanded', 'false');
    }

    botonMenuMovil.addEventListener('click', function (evento) {
        evento.stopPropagation();
        const abierto = contenedorNav.classList.toggle('menu-abierto');
        botonMenuMovil.setAttribute('aria-expanded', abierto ? 'true' : 'false');
    });

    document.addEventListener('click', function (evento) {
        if (!contenedorNav.contains(evento.target)) {
            cerrarMenuMovil();
        }
    });

    document.addEventListener('keydown', function (evento) {
        if (evento.key === 'Escape') {
            cerrarMenuMovil();
        }
    });

    window.addEventListener('resize', function () {
        if (window.innerWidth > 768) {
            cerrarMenuMovil();
        }
    });
});
// <<< FIN ADENDO AJUSTES GENERALES
