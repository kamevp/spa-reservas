const API_URL = "http://127.0.0.1:8000";

let reservaEnEdicion = null; // id de la reserva que se está editando (o null si es nueva)

const form = document.getElementById("form-reserva");
const botonSubmit = document.getElementById("btn-guardar");

// ================================
// Cargar reservas desde el backend
// ================================
async function cargarReservas() {
    try {
        const respuesta = await fetch(`${API_URL}/reservas`);
        const reservas = await respuesta.json();

        const tabla = document.getElementById("tabla-reservas");
        tabla.innerHTML = ""; // Limpiar tabla

        reservas.forEach(reserva => {
            const fila = document.createElement("tr");
            fila.innerHTML = `
                <td>${reserva.cliente}</td>
                <td>${reserva.servicio}</td>
                <td>${reserva.fecha}</td>
                <td>${reserva.hora}</td>
                <td>${reserva.duracion}</td>
                <td>${reserva.estado}</td>
            `;

            // Celda de acciones
            const celdaAcciones = document.createElement("td");
            celdaAcciones.innerHTML = `
                <button class="btn-accion btn-editar" data-id="${reserva.id}">Editar</button>
                <button class="btn-accion btn-eliminar" data-id="${reserva.id}">Eliminar</button>
            `;
            fila.appendChild(celdaAcciones);

            tabla.appendChild(fila);
        });

        engancharBotonesAccion();

    } catch (error) {
        console.error("Error cargando reservas:", error);
    }
}

// ================================
// Conectar botones Editar / Eliminar
// ================================
function engancharBotonesAccion() {
    document.querySelectorAll(".btn-editar").forEach(btn => {
        btn.addEventListener("click", () => {
            const id = btn.dataset.id;
            iniciarEdicion(id);
        });
    });

    document.querySelectorAll(".btn-eliminar").forEach(btn => {
        btn.addEventListener("click", () => {
            const id = btn.dataset.id;
            eliminarReserva(id);
        });
    });
}

// ================================
// Cargar una reserva en el formulario para editarla
// ================================
async function iniciarEdicion(id) {
    try {
        const resp = await fetch(`${API_URL}/reservas/${id}`);
        if (!resp.ok) {
            alert("No se pudo obtener la reserva");
            return;
        }

        const reserva = await resp.json();

        // Llenar formulario
        document.getElementById("cliente").value = reserva.cliente;
        document.getElementById("servicio").value = reserva.servicio;
        document.getElementById("fecha").value = reserva.fecha;
        document.getElementById("hora").value = reserva.hora;
        document.getElementById("duracion").value = reserva.duracion.replace(" min", "");
        document.getElementById("estado").value = reserva.estado;

        reservaEnEdicion = id;
        botonSubmit.textContent = "Guardar cambios";

        window.scrollTo({ top: form.offsetTop - 50, behavior: "smooth" });

    } catch (error) {
        console.error("Error iniciando edición:", error);
    }
}

// ================================
// Eliminar una reserva
// ================================
async function eliminarReserva(id) {
    const confirmar = window.confirm("¿Seguro que quieres eliminar esta reserva?");
    if (!confirmar) return;

    try {
        const resp = await fetch(`${API_URL}/reservas/${id}`, {
            method: "DELETE"
        });

        if (!resp.ok) {
            alert("No se pudo eliminar la reserva");
            return;
        }

        await cargarReservas();
        alert("Reserva eliminada correctamente");

    } catch (error) {
        console.error("Error eliminando reserva:", error);
    }
}

// ================================
// FORMULARIO - CREAR / ACTUALIZAR
// ================================
form.addEventListener("submit", async function (e) {
    e.preventDefault();

    const reservaData = {
        cliente: document.getElementById("cliente").value,
        servicio: document.getElementById("servicio").value,
        fecha: document.getElementById("fecha").value,
        hora: document.getElementById("hora").value,
        duracion: document.getElementById("duracion").value + " min",
        estado: document.getElementById("estado").value
    };

    try {
        let url = `${API_URL}/reservas`;
        let metodo = "POST";

        // Si hay algo en edición, usamos PUT
        if (reservaEnEdicion !== null) {
            url = `${API_URL}/reservas/${reservaEnEdicion}`;
            metodo = "PUT";
        }

        const respuesta = await fetch(url, {
            method: metodo,
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(reservaData)
        });

        if (!respuesta.ok) {
            alert("Error al guardar la reserva");
            return;
        }

        // Recargar la tabla
        await cargarReservas();

        // Limpiar formulario y estado
        form.reset();
        reservaEnEdicion = null;
        botonSubmit.textContent = "Guardar reserva";

        alert("Reserva guardada correctamente 🎉");

    } catch (error) {
        console.error("Error guardando reserva:", error);
    }
});

// Ejecutar cuando se cargue la página
cargarReservas();



