from flask import Blueprint, render_template, request, jsonify
from app.ml_model.predictor import ModelPredictor

main = Blueprint('main', __name__)
predictor = ModelPredictor()

@main.route('/')
def index():
    """Página principal con el formulario de predicción"""
    return render_template('index.html')

@main.route('/predict', methods=['POST'])
def predict():
    """Endpoint para realizar predicciones de PM2.5"""
    try:
        # Obtener los datos del formulario
        data = request.get_json()
        features = data.get('features', [])
        
        # Validar que se proporcionaron los 4 valores necesarios
        if not features or len(features) != 4:
            return jsonify({
                'success': False,
                'error': 'Debe proporcionar exactamente 4 valores: SO2, NO2, RSPM y SPM'
            }), 400
        
        # Validar que todos sean números válidos
        try:
            features = [float(f) for f in features]
        except (ValueError, TypeError):
            return jsonify({
                'success': False,
                'error': 'Todos los valores deben ser números válidos'
            }), 400
        
        # Validar que no haya valores negativos
        if any(f < 0 for f in features):
            return jsonify({
                'success': False,
                'error': 'Los valores no pueden ser negativos'
            }), 400
        
        # Realizar la predicción
        prediction_result = predictor.predict(features)
        pm25_value = prediction_result['prediction']
        
        # Clasificar el nivel de calidad del aire según PM2.5
        if pm25_value <= 30:
            category = "Bueno"
            color = "#28a745"  # Verde
            description = "La calidad del aire es satisfactoria. El aire es limpio."
        elif pm25_value <= 60:
            category = "Moderado"
            color = "#ffc107"  # Amarillo
            description = "La calidad del aire es aceptable. Grupos sensibles pueden experimentar molestias."
        elif pm25_value <= 90:
            category = "Poco Saludable para Grupos Sensibles"
            color = "#fd7e14"  # Naranja
            description = "Grupos sensibles pueden experimentar efectos en la salud."
        elif pm25_value <= 120:
            category = "Poco Saludable"
            color = "#dc3545"  # Rojo
            description = "Todos pueden comenzar a experimentar efectos en la salud."
        else:
            category = "Muy Poco Saludable"
            color = "#6f42c1"  # Morado
            description = "Alerta de salud: todos pueden experimentar efectos más graves."
        
        return jsonify({
            'success': True,
            'prediction': {
                'pm25': round(pm25_value, 2),
                'category': category,
                'color': color,
                'description': description,
                'inputs': {
                    'SO2': round(features[0], 2),
                    'NO2': round(features[1], 2),
                    'RSPM': round(features[2], 2),
                    'SPM': round(features[3], 2)
                }
            }
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Error al realizar la predicción: {str(e)}'
        }), 500
