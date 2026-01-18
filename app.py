import streamlit as st
import pandas as pd
import joblib

model = joblib.load("Decision_Tree.pkl")
expected_columns = joblib.load("columns.pkl")

st.title("Ankylosing Spondylitis Risk Prediction")
st.markdown("Provide the following details to assess your risk:")

# Inputs
age = st.slider("Age", 15, 80, 30)
back_pain_years = st.slider("Back Pain Duration (Years)", 0, 30, 2)
inflammation = st.slider("Inflammation Level (1–10)", 1, 10, 5)

gender = st.selectbox("Gender", ["Male", "Female"])
morning_stiffness = st.selectbox("Morning Stiffness", ["Yes", "No"])
spinal_flex = st.selectbox(
    "Spinal Flexibility",
    ["Normal", "Reduced", "Severely Reduced"]
)
hla_b27 = st.selectbox("HLA-B27 Status", ["Positive", "Negative"])
fatigue = st.selectbox("Fatigue Level", ["Low", "Moderate", "High"])

if st.button("Predict"):

    raw_input = {
        "Age": age,
        "Back_Pain_Duration_Years": back_pain_years,
        "Inflammation_Level": inflammation,

        "Gender_Male": 1 if gender == "Male" else 0,
        "Morning_Stiffness_Yes": 1 if morning_stiffness == "Yes" else 0,

        "Spinal_Flexibility_Reduced": 1 if spinal_flex == "Reduced" else 0,
        "Spinal_Flexibility_Severely_Reduced": 1 if spinal_flex == "Severely Reduced" else 0,

        "HLA_B27_Status_Positive": 1 if hla_b27 == "Positive" else 0,

        "Fatigue_Level_Low": 1 if fatigue == "Low" else 0,
        "Fatigue_Level_Moderate": 1 if fatigue == "Moderate" else 0,
    }

    # Create DataFrame
    input_df = pd.DataFrame([raw_input])

    # Fill missing columns with 0
    for col in expected_columns:
        if col not in input_df.columns:
            input_df[col] = 0

    # Reorder columns
    input_df = input_df[expected_columns]

    # Predict
    prediction = model.predict(input_df)[0]

    if prediction == 1:
        st.error("⚠️ High Risk of Ankylosing Spondylitis")
    else:
        st.success("✅ Low Risk of Ankylosing Spondylitis")
