// =====================================
// DESPLAZAMIENTO SUAVE DEL MENÚ
// =====================================

document.querySelectorAll('.menu a').forEach(enlace => {

    enlace.addEventListener('click', function(event) {

        const destino = document.querySelector(
            this.getAttribute('href')
        );

        if (destino) {
            event.preventDefault();

            destino.scrollIntoView({
                behavior: 'smooth'
            });
        }

    });

});


// =====================================
// MENSAJE DE BIENVENIDA EN CONSOLA
// =====================================

console.log("Ollin Taekwondo Ayotla: página iniciada correctamente.");
