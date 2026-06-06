import streamlit as st
import pandas as pd
import joblib

# Load Model
model = joblib.load("novagen_model.pkl")

# Page Config
st.set_page_config(
    page_title="NovaGen Health Risk Predictor",
    page_icon="🩺",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #f8fafc;
}
h1 {
    text-align: center;
}
.stButton button {
    width: 100%;
    height: 60px;
    font-size: 20px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("🩺 NovaGen AI")
    st.markdown("---")
    st.info("""
    AI-Powered Health Risk Assessment System

    Features:
    • Health Risk Prediction
    • Lifestyle Analysis
    • Medical Assessment
    • Random Forest Model
    """)

# Title
st.title("🩺 NovaGen Health Risk Predictor")
st.markdown("### AI-Powered Health Assessment System")
st.markdown("---")

# Personal Information
st.subheader("👤 Personal Information")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", 1, 120)
    bmi = st.number_input("BMI", 10.0, 60.0)
    heart_rate = st.number_input("Heart Rate", 40, 200)

with col2:
    bp = st.number_input("Blood Pressure", 50, 250)
    cholesterol = st.number_input("Cholesterol", 50, 500)
    glucose = st.number_input("Glucose Level", 50, 500)

# Lifestyle
st.subheader("🏃 Lifestyle Factors")

col1, col2, col3 = st.columns(3)

with col1:
    sleep_hours = st.number_input("Sleep Hours", 0.0, 24.0)

with col2:
    exercise_hours = st.number_input("Exercise Hours", 0.0, 24.0)

with col3:
    water_intake = st.number_input("Water Intake (Litres)", 0.0, 10.0)

stress = st.slider("Stress Level", 1, 10, 5)

# Habits
st.subheader("🍔 Health Habits")

col1, col2 = st.columns(2)

with col1:
    smoking = st.selectbox("Smoking", ["No", "Yes"])

with col2:
    alcohol = st.selectbox("Alcohol", ["No", "Yes"])

smoking = 1 if smoking == "Yes" else 0
alcohol = 1 if alcohol == "Yes" else 0

# Medical Details
st.subheader("🏥 Medical Details")

col1, col2 = st.columns(2)

with col1:
    diet = st.number_input("Diet")
    mental = st.number_input("Mental Health")
    physical = st.number_input("Physical Activity")

with col2:
    medical = st.number_input("Medical History")
    allergies = st.number_input("Allergies")

# Diet Type
st.subheader("🥗 Diet Type")

col1, col2 = st.columns(2)

with col1:
    vegan = st.selectbox("Vegan", [0, 1])

with col2:
    vegetarian = st.selectbox("Vegetarian", [0, 1])

# Blood Group
st.subheader("🩸 Blood Group")

col1, col2, col3 = st.columns(3)

with col1:
    bg_ab = st.selectbox("Blood Group AB", [0, 1])

with col2:
    bg_b = st.selectbox("Blood Group B", [0, 1])

with col3:
    bg_o = st.selectbox("Blood Group O", [0, 1])

# Prediction Button
if st.button("🔍 Analyze Health Risk", use_container_width=True):

    BMI_Age = bmi * age
    Glucose_BMI = glucose * bmi
    BP_Age = bp * age
    Cholesterol_BMI = cholesterol * bmi
    HeartRate_Age = heart_rate * age
    BMI_Smoker = bmi * smoking

    input_data = pd.DataFrame([[
        age, bmi, bp, cholesterol, glucose,
        heart_rate, sleep_hours, exercise_hours,
        water_intake, stress, smoking, alcohol,
        diet, mental, physical, medical,
        allergies, vegan, vegetarian,
        bg_ab, bg_b, bg_o,
        BMI_Age, Glucose_BMI, BP_Age,
        Cholesterol_BMI, HeartRate_Age,
        BMI_Smoker
    ]], columns=[
        'Age', 'BMI', 'Blood_Pressure', 'Cholesterol',
        'Glucose_Level', 'Heart_Rate', 'Sleep_Hours',
        'Exercise_Hours', 'Water_Intake', 'Stress_Level',
        'Smoking', 'Alcohol', 'Diet', 'MentalHealth',
        'PhysicalActivity', 'MedicalHistory', 'Allergies',
        'Diet_Type__Vegan', 'Diet_Type__Vegetarian',
        'Blood_Group_AB', 'Blood_Group_B', 'Blood_Group_O',
        'BMI_Age', 'Glucose_BMI', 'BP_Age',
        'Cholesterol_BMI', 'HeartRate_Age', 'BMI_Smoker'
    ])

    prediction = model.predict(input_data)

    st.markdown("---")

    if prediction[0] == 1:
        st.error("⚠️ HIGHER HEALTH RISK DETECTED")

        st.warning("""
        Recommendations:
        • Maintain a healthy diet
        • Exercise regularly
        • Monitor vital signs
        • Consult a healthcare professional
        """)

    else:
        st.success("✅ HEALTHY PROFILE DETECTED")
        st.balloons()

        st.info("""
        Great Job!

        • Continue healthy habits
        • Maintain exercise routine
        • Get adequate sleep
        • Stay hydrated
        """)

    st.subheader("📊 Health Metrics")

    c1, c2, c3 = st.columns(3)

    c1.metric("BMI", round(bmi, 2))
    c2.metric("Glucose", glucose)
    c3.metric("Blood Pressure", bp)