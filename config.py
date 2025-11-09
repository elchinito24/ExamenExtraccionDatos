import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key'
    MODEL_PATH = os.path.join(os.path.dirname(__file__), 'app', 'ml_model', 'Modelo_RandomForest.pkl')
