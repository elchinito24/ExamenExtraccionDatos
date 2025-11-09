import joblib
import numpy as np
from config import Config
import os

class ModelPredictor:
    def __init__(self):
        self.model = None
        self.load_model()
    
    def load_model(self):
        """Carga el modelo entrenado desde el archivo .pkl"""
        try:
            if os.path.exists(Config.MODEL_PATH):
                self.model = joblib.load(Config.MODEL_PATH)
                print("✓ Modelo cargado exitosamente")
            else:
                print(f"⚠ Advertencia: No se encontró el modelo en {Config.MODEL_PATH}")
                print("  Coloca tu modelo entrenado en app/ml_model/trained_model.pkl")
                self.model = None
        except Exception as e:
            print(f"✗ Error al cargar el modelo: {e}")
            self.model = None
    
    def predict(self, features):
        """
        Realiza una predicción con el modelo cargado
        
        Args:
            features: Lista de características para la predicción
            
        Returns:
            Diccionario con la predicción y probabilidades (si aplica)
        """
        if self.model is None:
            raise Exception("El modelo no está cargado. Asegúrate de tener el archivo trained_model.pkl en app/ml_model/")
        
        # Convertir features a numpy array
        X = np.array(features).reshape(1, -1)
        
        # Realizar predicción
        prediction = self.model.predict(X)
        
        # Si el modelo tiene predict_proba (clasificación)
        try:
            probability = self.model.predict_proba(X)
            return {
                'prediction': int(prediction[0]),
                'probability': probability[0].tolist()
            }
        except:
            # Para modelos de regresión
            return {
                'prediction': float(prediction[0])
            }
