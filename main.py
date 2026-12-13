
import streamlit as st
import pickle
import numpy as np

# Load trained model
model_path = r"C:\Users\Student\Desktop\Ray\mpgweight.pkl"

with open(model_path, "rb") as file:
    model = pickle.load(file)

# App title
st.title("Weight to MPG Prediction")
st.write("Predict MPG based on vehicle weight.")

# User input
weight = st.number_input(
    "Enter Vehicle Weight",
    min_value=0.0,
    value=2500.0
)

# Prediction button
if st.button("Predict MPG"):

    input_data = np.array([[weight]])

    prediction = model.predict(input_data)

    st.success(f"Predicted MPG: {prediction[0]:.2f}")
