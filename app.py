import streamlit as st
import numpy as np
import pickle
import tensorflow as tf

keras_dense = tf.keras.layers.Dense
_keras_dense_init = keras_dense.__init__

def _compat_dense_init(self, *args, **kwargs):
    kwargs.pop("quantization_config", None)
    _keras_dense_init(self, *args, **kwargs)

keras_dense.__init__ = _compat_dense_init

# Load the saved model and scaler
@st.cache_resource
def load_assets():
    with open('model.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('scaler.pkl', 'rb') as f:
        scaler = pickle.load(f)
    return model, scaler

try:
    model, scaler = load_assets()
except Exception as e:
    st.error(f"Error loading model or scaler: {e}")

st.title("Diabetes Prediction App")
st.write("Enter the patient's details below to predict the likelihood of diabetes.")

# Input fields for the features
pregnancies = st.number_input("Pregnancies", min_value=0, max_value=20, value=0, step=1)
glucose = st.number_input("Glucose", min_value=0, max_value=300, value=120, step=1)
blood_pressure = st.number_input("Blood Pressure (mm Hg)", min_value=0, max_value=200, value=70, step=1)
skin_thickness = st.number_input("Skin Thickness (mm)", min_value=0, max_value=100, value=20, step=1)
insulin = st.number_input("Insulin (mu U/ml)", min_value=0, max_value=900, value=80, step=1)
bmi = st.number_input("BMI", min_value=0.0, max_value=70.0, value=30.0, step=0.1)
diabetes_pedigree = st.number_input("Diabetes Pedigree Function", min_value=0.0, max_value=3.0, value=0.5, step=0.01)
age = st.number_input("Age", min_value=1, max_value=120, value=30, step=1)

if st.button("Predict"):
    # Prepare features as a 2D array
    features = np.array([[pregnancies, glucose, blood_pressure, skin_thickness, insulin, bmi, diabetes_pedigree, age]])
    
    # Scale the input features
    scaled_features = scaler.transform(features)
    
    # Make prediction
    prediction_prob = model.predict(scaled_features)[0][0]
    prediction = 1 if prediction_prob >= 0.5 else 0
    
    st.subheader("Prediction Results:")
    if prediction == 1:
        st.error(f"The patient is likely to have diabetes. (Probability: {prediction_prob:.2%})")
    else:
        st.success(f"The patient is unlikely to have diabetes. (Probability: {prediction_prob:.2%})")