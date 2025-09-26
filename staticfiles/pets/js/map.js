// Función para inicializar el mapa
function initMap() {
    const map = L.map('map-container').setView([4.6097, -74.0817], 12); // Coordenadas de ejemplo (Bogotá)

    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '© OpenStreetMap contributors'
    }).addTo(map);

    // Array para almacenar los marcadores
    let markers = [];

    // Si el usuario es administrador, habilitar la función de agregar marcadores
    if (isAdmin) {
        map.on('click', function(e) {
            const lat = e.latlng.lat;
            const lng = e.latlng.lng;
            
            // Crear formulario para agregar información del animal
            const form = `
                <form id="animalForm">
                    <h3>Registrar Animal</h3>
                    <input type="text" placeholder="Nombre" id="nombre">
                    <input type="text" placeholder="Especie" id="especie" required>
                    <input type="text" placeholder="Raza" id="raza">
                    <input type="number" placeholder="Edad" id="edad">
                    <textarea placeholder="Estado de salud" id="salud"></textarea>
                    <textarea placeholder="Descripción" id="descripcion"></textarea>
                    <button type="submit">Guardar</button>
                </form>
            `;

            // Crear marcador y popup
            const marker = L.marker([lat, lng]).addTo(map);
            marker.bindPopup(form).openPopup();

            // Agregar marcador al array
            markers.push(marker);
        });
    }
}

// Función para cargar los marcadores existentes desde la base de datos
function loadMarkers() {
    // Aquí iría la lógica para cargar los marcadores desde la base de datos
    // y mostrarlos en el mapa usando la función addMarker
}

// Función para agregar un marcador al mapa
function addMarker(lat, lng, animalInfo) {
    const marker = L.marker([lat, lng]).addTo(map);
    const popupContent = `
        <div class="marker-info">
            <h3>${animalInfo.nombre || 'Animal sin nombre'}</h3>
            <p><strong>Especie:</strong> ${animalInfo.especie}</p>
            <p><strong>Raza:</strong> ${animalInfo.raza || 'No especificada'}</p>
            <p><strong>Edad:</strong> ${animalInfo.edad || 'No especificada'}</p>
            <p><strong>Estado de salud:</strong> ${animalInfo.salud}</p>
            <p><strong>Descripción:</strong> ${animalInfo.descripcion}</p>
        </div>
    `;
    marker.bindPopup(popupContent);
}