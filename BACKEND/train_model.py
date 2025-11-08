import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
import pickle

# Sample training data structure (you would need to replace this with real data)
def create_sample_data():
    np.random.seed(42)
    n_samples = 1000
    
    data = {
        'age': np.random.normal(45, 15, n_samples),
        'weight': np.random.normal(70, 15, n_samples),
        'bmi': np.random.normal(25, 5, n_samples),
        'blood_glucose': np.random.normal(100, 25, n_samples),
        'blood_pressure': np.random.normal(80, 10, n_samples),
        'insulin': np.random.normal(79, 20, n_samples),
        'skin_thickness': np.random.normal(20, 5, n_samples),
        'family_history': np.random.uniform(0, 2.5, n_samples),
        'sugar_consumption': np.random.randint(0, 4, n_samples),
        'water_consumption': np.random.randint(0, 4, n_samples),
        'alcohol_consumption': np.random.randint(0, 4, n_samples),
        'tiredness': np.random.randint(0, 2, n_samples),
        'urination': np.random.randint(0, 2, n_samples),
        'weight_changes': np.random.randint(0, 2, n_samples),
        'vision_problems': np.random.randint(0, 2, n_samples)
    }
    
    # Create target variable (diabetes) based on features
    features = np.column_stack(list(data.values()))
    probabilities = 1 / (1 + np.exp(-0.01 * np.sum(features, axis=1)))
    diabetes = (np.random.random(n_samples) < probabilities).astype(int)
    
    data['diabetes'] = diabetes
    return pd.DataFrame(data)

def train_model():
    # Load or create dataset
    df = create_sample_data()  # Replace with real data loading when available
    
    # Separate features and target
    X = df.drop('diabetes', axis=1)
    y = df['diabetes']
    
    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Scale the features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train the model
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train_scaled, y_train)
    
    # Save the model
    with open('model/diabetes_model.pkl', 'wb') as file:
        pickle.dump(model, file)
    
    # Print model performance
    train_score = model.score(X_train_scaled, y_train)
    test_score = model.score(X_test_scaled, y_test)
    print(f"Train accuracy: {train_score:.4f}")
    print(f"Test accuracy: {test_score:.4f}")

if __name__ == "__main__":
    train_model()