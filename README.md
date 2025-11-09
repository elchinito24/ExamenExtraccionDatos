# Flask ML Application

Aplicación web con Flask para realizar predicciones con modelos de Machine Learning.

## Instalación

1. Crear entorno virtual:
```bash
python -m venv venv
venv\Scripts\activate
```

2. Instalar dependencias:
```bash
pip install -r requirements.txt
```

3. Colocar tu modelo entrenado en `app/ml_model/trained_model.pkl`

4. Ejecutar la aplicación:
```bash
python run.py
```

5. Abrir en el navegador: http://127.0.0.1:5000

## Estructura del Proyecto

- `app/` - Código principal de la aplicación
- `app/ml_model/` - Modelo de ML y predictor
- `app/templates/` - Plantillas HTML
- `app/static/` - Archivos estáticos (CSS, JS)
- `run.py` - Punto de entrada de la aplicación
- `config.py` - Configuración de la aplicación

## Uso

1. Accede a la página principal
2. Ingresa los valores de las características en el formulario
3. Haz clic en "Predecir" para obtener el resultado del modelo
