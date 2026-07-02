import streamlit as st
import pickle

# Load model and scaler
with open("diabetes_model.pkl", "rb") as file:
    model, scaler = pickle.load(file)

# Title
st.title("🩺 Diabetes Prediction using KNN")

st.write("Enter the patient's details below:")

# Input Fields
glucose = st.number_input("Glucose Level", min_value=50, max_value=250, value=120)

bmi = st.number_input("BMI", min_value=10.0, max_value=50.0, value=25.0)

age = st.number_input("Age", min_value=18, max_value=100, value=30)

physical_activity = st.number_input("Physical Activity (Hours/Week)", min_value=0, max_value=10, value=5)

family_history = st.selectbox("Family History", ["No", "Yes"])

# Convert Yes/No to 0/1
family_history = 1 if family_history == "Yes" else 0

# Prediction
if st.button("Predict"):

    input_data = [[
        glucose,
        bmi,
        age,
        physical_activity,
        family_history
    ]]

    # Scale the input
    input_data = scaler.transform(input_data)

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠️ Prediction: Diabetes - Yes")
    else:
        st.success("✅ Prediction: Diabetes - No")