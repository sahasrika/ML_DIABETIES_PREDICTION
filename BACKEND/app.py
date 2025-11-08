from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import numpy as np
import pickle
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Configure for production
app.config['ENV'] = os.getenv('FLASK_ENV', 'production')
app.config['DEBUG'] = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'

# Load the model
model_path = os.path.join(os.path.dirname(__file__), 'model', 'diabetes_model.pkl')
model = None

def load_model():
    global model
    try:
        with open(model_path, 'rb') as file:
            model = pickle.load(file)
    except Exception as e:
        print(f"Error loading model: {str(e)}")
        model = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        
        # Extract features from the request
        features = [
            float(data['age']),
            float(data['weight']),
            float(data['bmi']),
            float(data['blood_glucose']),
            float(data['blood_pressure']),
            float(data['insulin']),
            float(data['skin_thickness']),
            float(data['family_history']),
            int(data['sugar_consumption']),
            int(data['water_consumption']),
            int(data['alcohol_consumption']),
            int(data['tiredness']),
            int(data['urination']),
            int(data['weight_changes']),
            int(data['vision_problems'])
        ]
        
        # Make prediction
        features_array = np.array(features).reshape(1, -1)
        prediction = model.predict(features_array)
        probability = model.predict_proba(features_array)
        
        risk_probability = float(probability[0][1])
        risk_level = "High Risk" if prediction[0] == 1 else "Low Risk"
        
        return jsonify({
            'status': 'success',
            'prediction': risk_level,
            'probability': risk_probability
        })
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 400

# Ensure model is loaded when the module is imported (important for gunicorn)
load_model()

if __name__ == '__main__':
    # Use PORT env var when available (platforms like Railway/Heroku/Docker)
    port = int(os.getenv('PORT', 5000))
    # Bind to all interfaces so the container/platform can route traffic to the app
    app.run(host='0.0.0.0', port=port, debug=app.config['DEBUG'])