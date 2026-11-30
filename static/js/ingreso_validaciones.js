// =====================================================
// ARCHIVO:    ingreso validaciones.js
// FUNCION:    Validaciones del lado del cliente para el
//             formulario de inicio de sesion - CU-02
// =====================================================

// document: Objeto global del navegador que representa el
//           documento HTML actual y proporciona metodos para
//           acceder y manipular sus elementos
//
// addEventListener(): Metodo utilizado para registrar un
//                     controlador de eventos sobre el objeto
//                     document
//                     Recibe:
//                     1. El nombre del evento que se desea escchar
//                     2. La funcion que se ejecutara cuando ocurra
//
// 'DOMContentLoades': Evento el documento que se dispara cuando
//                     el navegador termina de interpretar el HTML
//                     y construye el DOM (Document Object Model)
//                     Permite ejecutar codigo JavaScript cuando los
//                     elementos HTML ya esta disponibles
//
// function(): Funcion anonima utilizada como callback del evento
//             Se ejecutara automaticamente cuando ocurra
//             'DOMContentLoaded'
//
// La instruccion registra un controlador de eventos que espera a
// que el DOM del documento este completamente construido antes
// de ejecutar las instrucciones contenidas dentro de la funcion
document.addEventListener('DOMContentLoaded',function() {

    // const: Palabra reservada de JavaScript utilizada para declarar
    //        una constante cuyo valor no puede ser reasignado.
    //
    // formulario: Nombre de la constante que almacenara la referencia
    //             al elemento HTML correspondiente al formulario
    //             de inicio de sesion
    //
    // document.getElementById(): Metodo que busca dentro del DOM
    //                            un elemento cuyo atributo "id"
    //                            coincida con el valor proporcionado
    //
    // 'formulario-ingreso': Identificador HTML del formulario definido
    //                       en "ingreso.html"
    //
    // La instruccion localiza el formulario mediante su atributo
    // "id" y almacena la referncia al elemento en la constante
    // "formulario" para utilizarlo posteriormente en JavaScript
    const formulario = document.getElementById('formulario-ingreso');

    // formulario: Referencia al elemento HTML del formulario obtenida
    //             previamente mediante document.getElementById()
    //
    // addEventListener(): Metodo de JavaScript utilizado para registrar
    //                     una funcion que sera ejecutada como cuando ocurra
    //                     un evento especifico sobre el formulario
    //
    // 'submit': Evento que se produce cuando el formulario intenta
    //           enviarse, por ejemplo, al pulsar el boton "Ingresar"
    //
    // function(evento): Funcion callback que sera ejecutada cuando se
    //                   produzca el evento "submit"
    // evento: Parametro que recibe el objeto Event generado por el
    //         navegador para representar el evento ocurrido
    //
    // La instruccion intercepta el evento de envio del formulario para
    // ejecutar previamente las validaciones definidas en JavaScript
    formulario.addEventListener('submit', function(evento) {

        // Bloqueamos el envio automatico para validar primero
        // evento: Objeto Event recibido por la funcion callback
        //
        // preventDefault(): Metodo del objeto Event que cancela el
        //                   comportamiento predeterminado del evento
        //
        // En un formulario, el comportamiento predeterminado del evento
        // "submit" es enviar los datos al servidor
        //
        // La instruccion evita temporalmente ese envio para permitir
        // ejecutar primero  las validaciones del formulario
        evento.preventDefault();

        // Borramos rastro de errores anteriores
        // limpiarErrores(): Funcion dentro del mismo archivo JavaScript
        //
        // Su funcion es eliminar los mensajes de error anteriores y
        // retirar las clases CSS asociadas a campos invalidos
        //
        // La instruccion restablece el estado visual del formulario
        // antes de iniciar una nueva validacion
        limpiarErrores();

        // Semaforo de validacion
        // let: Palabra reservada de JavaScript utilizada para declarar
        //      una variable cuyo valor puede modificarse posteriormente
        //
        // esValido: Variable utilizada como indicador general del estado
        //           de validacion delformulario
        //
        // true: Valor booleano que representa inicialmente un estado valido
        //
        // La instruccion inicia el proceso suponiendo que el formulario
        // es valido. Si alguna validacion falla, el valor cambiara a false
        let esValido = true;

        // Este incremento solo tiene 2 validaciones en JavaScript
        // (las demas son exclusivamente Python - ver Guia de Desarrollo de la Capa Modelo)
        // ValidarObligatorios(): Funcion que verifica que los campos
        //                        correo_electronico y contrasena no esten vacios
        //
        // !: Operador logico NOT que invierte el valor booleano retornado
        //
        // Si validarObligatorios() retorna flase, entonces:
        // !false - true
        //
        // esValido = false:
        // Modifica el indicador general para señalar que el formulario contiene un error
        //
        // La instruccion ejecuta la primera validacion del formulario
        if (!validarObligatorios()) esValido = false;

        // validarFormatoCorreo(): Funcion que verifica que el contenido
        // del campo correo electronico cumpla con el patron basico definido mediante
        // una expresion regular
        //
        // Si la funcion retorna false, esValido tambien se establece en false
        //
        // La instruccion ejecuta la segunda validacion del formulario
        if (!validarFormatoCorreo()) esValido = false

        // Si todo esta en verde, se envia al servidor
        // esValido: Variable que contiene el resultado acumulado de las
        // validaciones anteriores
        //
        // if: Estructura condicional que ejecuta el bloque unicamente
        //     cuando la condicion evaluada es verdadera
        //
        // Si esValido es true, significa que las dos validaciones
        // anteriores fueron superadas correctamente
        if (esValido) {

            // formulario.submit(): Metodo del elemento HTMlFormElement
            //                      utilizado para enviar manualmente el formulario
            //
            // A diferencia del envio automatico interceptado mediante
            // el evento "submit", esta llamada realiza el envio despues
            // de que las validaciones JavaScript hayan sidp superadas
            //
            // La instruccion envia los datos del formulario hacia la
            // URL definida en su atributo "action"
            formulario.submit();
        }

    // Cierre de la funcion callback asociada al evento "submit"
    });

    // Verifica que Correo electronico y Contraseña no esten vacios
    // function: Palabra reservada de JavaScript utilizada para declarar una funcion
    // validarObligatorios: Nombre de la funcion encargada de verificar
    // que los campos obligatorios del formulario contengan informacion
    // (): Inidica que la funcion no recibe parametros directamente
    // La instruccion define la funcion encargada de validar que los
    // campos de correo electronico y contraseña no esten vacios
    function validarObligatorios() {

        // let: Palabra reservada de JavaScript utilizada para declarar
        //      una variable cuyo valor puede modificarse posteriormente
        // ok: Variable boolena utilizada para almacenar el resultado
        //     general de la validacion
        // true: Valor inicial que indica que, hasta ese momento, no se
        //       ha detectado ningun error
        // La variable se inicializa en true y cambiara a false si alguna
        // de los campos obligatorios se encuentra vacio
        let ok = true;

        // const: Palabra reservada utilizada para declarar una constante
        //        cuyo valor no puede ser reasignado
        // campos: Constante que almacena un arreglo (Array) con los
        //         identidicadores HTML de los campos que seran validados
        // []: Sintaxis utilizada para crear un arreglo en JavaScript
        // 'correo electronico': Identificador del campo correo
        // 'contrasena': Identificador del campo de contraseña
        // La instruccion define la coleccion de campos que la funcion debe comprobar
        const campos = ['correo_electronico', 'contrasena'];

        
        // forEach(): Metodo de los arreglos utilizado para recorrer
        //            cada elemento de la coleccion
        // id: Parametro de la funcion flecha que recibe el identificador
        //     del elemento actual del arreglo
        // =>: Operador utilizado para definir una funcion flecha (Arrow Function)
        // La instruccion recorre cada identificador alamacenado en
        // "campos" u ejecuta el bloque para cada uno
        campos.forEach(id => {

            // const: Declara una constante cuyo valor no puede reasignarse
            // input: Variable que alamacena la referncia al elemento HTML
            //        correspondiente al identificador actual
            // document.getElementById(): Metodo que busca en el DOM el
            // elemento cuyo atributo "id" coincide con el valorrecibido
            // id: Identificador actual tomado del arreglo "campos"
            // La instruccion localiza el campo correspondiente y alamacena
            // su referencia en la constante "input"
            const input = document.getElementById(id);

            // if: Estructura condicional que ejecuta un bloque cuando
            // la condicion evaluada es verdadera
            // input.value: Propiedad que contiene el contenido actual
            //              introducido en el campo
            // trim(): Metodo de las cadenas que elimina espacios en
            //         blanco al inicio y al final del texto
            // ===: Operador de comparacion estricta que compara valor
            //      y tipo de dato
            // "": Cadena vacia utilizada para representar aausencia de contenido
            // La condicion comprueba si el campo esta vacio despues
            // de eliminar los espacios en blanco externos
            if (input.value.trim() === "") {

                // mostrarError(): Funcion definida en el mismo archivo
                // que muestra un mensaje de error asociado al campo indicado
                // id: Identificador del campo que presenta el error
                // "Este campo es obligatorio": Mensaje que sera mostrado al usuario
                // La instruccion genera el mensaje de error correspondiente
                // al campo que se encuentra vacio
                mostrarError(id, "Este campo es obligatorio");

                // ok: Variable que almacena el stado general de la validacion
                // false: Valor booleano que indica que la validacion no fue superada
                // La instruccion cambia el estado general a false porque
                // se encontro un campo obligatorio sin contenido
                ok = false;
            }
        });

        // return: Palabra reservada de JavaScript utilizada para
        //         finalizar la ejecucion de la funcion y devolver
        //         un valor al codigo que realizo la llamada
        // ok: Contiene el resultado final de la validacion
        //     true - todos los campos tienen contenido
        //     false - al menos uno de los campos esta vacio
        // La instruccion devuelve el resultado de la validacion
        return ok;
    }

    // Valida que el correo tenga formato usuario@dominio.com
    // function: Palabra reservada de JavaScript utilizada para declarar una funcion
    // validarFormatoCorreo: Nombre de la funcion encargada de
    //                       comprobar que el contenido del campo
    //                       de correo tenga una estructura valida
    // (): Indica que la funcion no recibe parametros directamente
    // La instruccion define la funcion encargada de validar el
    // formato del correo electronico
    function validarFormatoCorreo() {

        // const: Palabra reservada utilizada para declarar una
        //        constante cuyo valor no puede ser reasignado
        // correo: Constante que almacena la referencia al elemento
        //         HTML correspondiente al campo de correo
        // document.getElementById(): Metodo que busca en el DOM un
        //                            elemento cuyo atributo "id"
        //                            coincida con el valor indicado
        // 'correo_electronico': Identificador del campo de correo
        //                       definido en el formulario HTML
        // La instruccion localiza el campo de correo en el DOM y
        // almacena su referencia en la constante "correo"
        const correo = document.getElementById('correo_electronico');

        // const: Declara una constante
        // patron: Variable que almacena una expresion regular
        //         utilizada como patron de validacion
        //
        // ^: Indica el inicio de la cadena
        // [^\s@]+: Exige uno o mas caracteres que no sean espacios
        //          en blanco ni el caracter "@"
        // @: Exige la presencia del caracter "@"
        // [^\s@]+: Exige uno o mas caracteres despues del "@" que
        //          tampoco sean espacios ni otro "@"
        // \.: Representa un punto literal "." dentro de la expresion
        //     regular
        // [^\s@]+: Exige uno o mas caracteres despues del punto
        // $: Indica el final de la cadena
        //
        // La expresion regular establece la estructura basica que
        // debe cumplir el correo electronico
        const patron = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        // if: Estructura condicional que ejecuta el bloque cuando
        //     la expresion evaluada resulta verdadera
        //
        // correo.value: Propiedad que contiene el valor ingresado
        //               actualmente en el campo
        //
        // trim(): Metodo de las cadenas de texto que elimina espacios
        // en blanco al inicio y al final
        //
        // !== "": Comprueba que el campo no este vacio
        //
        // &&: Operador logico AND. Ambas condiciones deben ser
        //     verdaderas para que el resultado sea true
        //
        // !: Operador logico NOT que invierte el resultado booleano
        //
        // patron.test(correo.value): Metodo test() de una expresion
        //                            regular que comprueba si el valor
        //                            del campo coincide con el patron
        //
        // La condicion verifica dos situaciones
        // 1. Que el correo no este vacio
        // 2. Que el correo no cumpla con el patron definido
        //
        // Si ambas condiciones se cumplen, el correo se considera
        // invalido y se ejecuta el bloque condicional
        if (correo.value.trim() !== "" && !patron.test(correo.value)) {

            // mostrarError(): Funcion definida en el mismo archivo
            //                 utilizada para mostrar visualmente un
            //                 mensaje de error asociado al campo
            //
            // 'correo electronico': Identificador del campo que presenta
            //                       el error
            //
            // Mensaje: Texto que se mostrara al usuario cuando el
            //          correo no cumpla el patron definido
            //
            // La instruccion genra el mensaje de errror asociado al
            // campo de correo electronico
            mostrarError('correo_electronico',
                "Correo electronico invalido. Verifique e intente nuevamente");

            // return: Palabra reservada de JavaScript que finaliza
            //         la ejecucion de la funcion y devuelve un valor
            //
            // false: Valor booleano que indica que la validacion
            //        no fue superada
            //
            // La instruccion finaliza la funcion e informa al codigo
            // que realizo la llamada que el correo no cumple con
            // el formato esperado
            return false
        }

        // return: Finaliza la ejecucion de la funcion y devuelve
        //         un valor booleano
        //
        // true: Indica que esta validacion fue superada
        //
        // La instruccion se ejecuta cuando:
        // - El campo esta vacio, dejando esa comprobacion a
        //   validarObligatorios()
        // - El correo cumple con el patron definido
        return true;
    }

    // Dibuja el mensaje de error junto al campo correspondiente
    // function: Palabra reservada de JavaScript utilizada para
    //           declarar una funcion
    // mostrarError: Nombre de la funcion encargada de mostrar
    //               visualmente un mensaje de error asociado a un
    //               elemento del formulario
    // id: Parametro que recibe el identificador HTML del elemento
    //     que presenta el error
    // mensaje: Parametro que recibe el texto que se mostrara al usuario
    // La instruccion define una funcion reutilizable que recibe el
    // identificador del campo y el mensaje correspondiente para
    // mostrar el error en la interfaz
    function mostrarError(id, mensaje) {

        // const: Palabra reservada utilizada para declara una constante
        // span: Constante que almacenara la referencia al eleemento HTML
        //       destinadp a mostrar el mensaje de error
        // document.getElementById(): Metodo del objeto document que
        //                            busca un elemento del DOM cuyo
        //                            atributo "id" coincida con el valor indicado
        // 'error-' + id: Operador + utilizado para concatenar caddenas
        //                Construye dinamicamente el identificador
        //                del elemento donde se mostrara el mensaje
        //
        // Por ejemplo:
        // id= "correo_Electronico"
        // resultado = "error=correo_electronico"
        //
        // La instruccion localiza el elemento destinado a mostrar
        // el mensaje de error y guarda su referencia en "span"
        const span = document.getElementById('error-' + id);


        // const: Declara una constante
        // input: Constante que almacenara la referencia al elemento
        //        HTML que origino el error
        // document.getElementById(id): Busca directamente en el DOM
        //                              el elemento cuyo atributo "id"
        //                              coincide con el parametro recibido
        //
        // La instruccion obtine el campo que presento el error y
        // almacena su referencia en "input"
        const input = document.getElementById(id);

        // if: Estructura condicional utilizada para comprobar el
        //     elemento encontrado existe
        // span: Referencia al elemento destinado a mostrar el error
        // si span contiene una referncia valida, la condicion se
        // evalua como verdadera
        //
        // La instruccion evita intentarmodificar un elemento que
        // no haya sido encontrado en el DOM
        if (span) {

            // textContent: Propiedad que permite obtener o modificar
            //              el conenido de texto de un elemento HTML
            // mensaje: Parametro que contiene el texto del error
            //
            // La instruccion reemplaza ele contenido textual del
            // elemento por el mensaje recibido
            span.textContent = mensaje;

            // sytle: Propiedad que permite acceder a los estilos
            //        CSS aplicados directamente al elemento
            // display: Propiedad CSS que controla como se muestra el elemento
            // 'block': Valor CSS que hace visible el elemento como
            //          un elemento de bloque
            //
            // La instruccion hace visible el contenedor del mensaje
            span.style.display = 'block';
        }

        //if: Estructura condicional que verifica si el elemento
        //    que origino el error fue encontrado correctamente
        // input: Referncia al elemento HTML valido
        //
        // La instruccion evita intenetar modificar un elemento que
        // no exista en el DOM
        if (input) {

            // classList: Propiedad del elemento HTML que proporciona
            //            acceso a la lista de clases CSS asociadas
            // add(): Metodo que agrega una clase CSS al elemento
            // 'input-error': Clase CSS utilizada para identificar
            //                visualmente un campo que presenta un error
            //
            // La instruccion agrega la clase "input-error" al campo
            // para aplicar el estilo visual correspondiente
            input.classList.add('input-error');
        }
    }

    // Limpia todos los mensajes de error antes de una nueva validacion
    // function: Palabra reservada de JavaScript utilizada para
    //           declara una funcion
    // limpiarErrores: Nombre de la funcion encargada de eliminar
    //                 los mensajes y estilos visuales generados
    //                 durante una validacion anterior
    // (): Indica que la funcion no recibe parametros directamente
    // La instruccion define la funcion que restablece el estado
    // visual del formulario antes de realizar una nueva validacion
    function limpiarErrores() {

        // document: Objeto global del navegador que representa el
        //           documento HTML actual
        // querySelecorAll(): Metodo que permite localizar todos los
        //                    elementos del DOM que coincidan con un
        //                    selector CSS determinado
        // 'error-campo': Selector CSS que identifica los elementos
        //                utilizados para mostrar mensajes de error
        // La instruccion obtine una coleccion con todos los elementos
        // que pertenecen a la clase "error-campo"
        // forEach(): Metodo utilizado paara recorrer cada elemento
        //            de la coleccion obtenida mediante querySelectorAll()
        // s: Parametro de la funcion flecha que representa el elemento
        //    actual durante cada iteracion
        // =>: SIntasix utilizada para declarar una funcion flecha
        // La instruccion eecuta el bloque para cada mensaje de error
        // encontrado en el documento
        document.querySelectorAll('.error-campo').forEach(s => {

            // textContent: Propiedad que permite obtener o modificar
            //              el contenido de texto de un elemento HTML
            // "": Cadena vacia que representa ausencia de contenido
            // La instruccion elimina el mensjae de error almacenado
            // actualmente en el elemento
            s.textContent = "";

            // style: Propiedad que permite accede a los estilos
            //        aplicados directamente al elemento
            // Display: Propiedad CSS que controla la forma en que
            //          el elemento se muestra
            // 'none': Valor CSS que oculta completamente el elemento
            // La instruccion oculta el elemento que contiene el
            // mensaje de error
            s.style.display = 'none';
        });

        // document.querySelectorAll(): Busca todos los elementos del DOM
        //                              que councidan con el selectro CSS
        // '.input-campo': Selector que identifica los campos de entra
        //                 del formulario
        // La instruccion obtiene todos los elementos que tienen la clase
        // "input-campo" para retirarles posteriormente el estado visual
        // de error
        // forEach(): Recorre cada uno de los elemento encontrados
        // i: Parametro que representa el elemento actual de la
        //    coleccion durante cada iteracion
        // La instruccion ejecuta el bloque para cada campo del formulario
        document.querySelectorAll('.input-campo').forEach(i => {

            // classList: Propiedad que proporciona acceso a la lista
            //            de clases CSS asociadas al elemento
            // remove(): Metodo utilizado para eliminar una clase CSS
            // 'input-error': Clase agregada previamente por mostrarError()
            //                para identificar visualmente un campo
            //                que presenta un error
            // La instruccion elimina la clase "input-error" y devuelve
            // el campo a su estado visual normal
            i.classList.remove('input-error');
        });

    // }: Llave de cierre correspondiente a la funcion limpiarErrores()
    //    Indica el final del bloque de instrucciones de la funcion
    }

// }: Llave de cierre correspondiente a la funcion anonima utilizada
//    como callback del evento DOMContentLoaded
//    Indica el final del bloque de codigo que se ejecuta cuando el
//    DOM ha sido completamente cargado
})