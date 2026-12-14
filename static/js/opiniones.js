// >>> INICIO ADENDO INCREMENTO 10 — INTERACCIÓN DE ESTRELLAS Y CONTADOR
// ───────────────────────────────────────────────────────────
// Elemento:           Controlador de estrellas y contador de caracteres (opiniones.js)
// Comentario técnico: Gestiona la selección visual de 1 a 5 estrellas y el contador de 500 caracteres en opiniones_cliente.html.
// Función técnica:    Actualiza el campo oculto calificacion, ilumina las estrellas seleccionadas y muestra N de 5 estrellas.
// Rol arquitectónico: Interacción de interfaz en la capa Vista (JavaScript vanilla, sin librerías externas).
// Diccionario:
//   - dataset.valor: atributo data-valor de cada botón de estrella (1 a 5).
// ───────────────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('.selector-estrellas').forEach(function (contenedor) {
        const inputOculto = contenedor.querySelector('input[type="hidden"][name="calificacion"]');
        const botones = contenedor.querySelectorAll('.estrella-btn');
        const etiqueta = contenedor.parentElement.querySelector('.etiqueta-estrellas');

        function pintarEstrellas(valorSeleccionado) {
            botones.forEach(function (btn) {
                const val = parseInt(btn.dataset.valor, 10);
                if (val <= valorSeleccionado) {
                    btn.classList.add('seleccionada');
                    btn.textContent = '★';
                } else {
                    btn.classList.remove('seleccionada');
                    btn.textContent = '☆';
                }
            });
            if (etiqueta) {
                etiqueta.textContent = valorSeleccionado > 0
                    ? valorSeleccionado + ' de 5 estrellas'
                    : 'Seleccione una calificación de 1 a 5 estrellas.';
            }
        }

        const valorInicial = parseInt(inputOculto ? inputOculto.value : '0', 10) || 0;
        if (valorInicial > 0) {
            pintarEstrellas(valorInicial);
        }

        botones.forEach(function (btn) {
            btn.addEventListener('click', function () {
                const val = parseInt(btn.dataset.valor, 10);
                if (inputOculto) {
                    inputOculto.value = String(val);
                }
                pintarEstrellas(val);
            });
        });
    });

    document.querySelectorAll('textarea[name="comentario"]').forEach(function (textarea) {
        const contador = textarea.parentElement.querySelector('.contador-caracteres');
        if (!contador) {
            return;
        }
        function actualizarContador() {
            contador.textContent = textarea.value.length + '/500 caracteres';
        }
        actualizarContador();
        textarea.addEventListener('input', actualizarContador);
    });
});
// <<< FIN ADENDO INCREMENTO 10
