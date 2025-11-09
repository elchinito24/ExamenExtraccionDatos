console.log('🚀 Flask ML App loaded successfully');

// Puedes agregar funciones JavaScript adicionales aquí
// Por ejemplo, validaciones, animaciones, etc.

// Función para formatear números
function formatNumber(num, decimals = 2) {
    return parseFloat(num).toFixed(decimals);
}

// Función para validar inputs numéricos
function validateNumericInput(input) {
    const value = parseFloat(input.value);
    if (isNaN(value)) {
        input.classList.add('invalid');
        return false;
    }
    input.classList.remove('invalid');
    return true;
}

// Event listener para validación en tiempo real (opcional)
document.addEventListener('DOMContentLoaded', function() {
    const numericInputs = document.querySelectorAll('input[type="number"]');
    
    numericInputs.forEach(input => {
        input.addEventListener('blur', function() {
            validateNumericInput(this);
        });
    });
});
