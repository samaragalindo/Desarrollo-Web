document.getElementById('userForm').addEventListener('submit', function(event) {
    const nombreInput = document.getElementById('nombre');
    const nombreValor = nombreInput.value;
    
    // Expresión regular: solo letras (incluyendo acentos y espacios)
    const soloLetras = /^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s]+$/;

    if (!soloLetras.test(nombreValor)) {
        alert("Error: El nombre solo debe contener letras.");
        event.preventDefault(); // Detiene el envío del formulario
    }
});