# SkillTrace - AI-Powered Placement Readiness Predictor
# Import required libraries for the Streamlit application.

import streamlit as st
import pandas as pd
import joblib
import os

# Configure Streamlit page

st.set_page_config(page_title="SkillTrace - Placement Predictor", page_icon="🎓", layout="wide")

# Application Header
st.title("🎓 SkillTrace")
st.subheader("AI-Powered Placement Readiness Predictor")

st.write(
    "Predict student placement Outcomes using Machine Learning"
    "based on academic performance and other student-related factors."
)

st.divider()

# Load saved ML models and preprocessor

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, ".." ,"Models")

lr_model = joblib.load(os.path.join(MODEL_DIR, "logistic_regression_model.pkl"))
rf_model = joblib.load(os.path.join(MODEL_DIR, "random_forest_model.pkl"))
preprocessor = joblib.load(os.path.join(MODEL_DIR, "preprocessor.pkl")) 

# Student Information Form
st.header("Enter Student Details")

col1, col2 = st.columns(2)

with col1:
    gender = st.selectbox("Gender", ["M", "F"])
    ssc_p = st.number_input("Secondary Education Percentage (SSC)", 0.0, 100.0, 60.0)
    hsc_p = st.number_input("Higher Secondary Percentage (HSC)", 0.0, 100.0, 60.0)
    hsc_s = st.selectbox("HSC Stream", ["Science", "Commerce", "Arts"])
    
with col2:
    ssc_b = st.selectbox("SSC Board", ["Central", "Others"])
    hsc_b = st.selectbox("HSC Board", ["Central", "Others"])
    degree_t = st.selectbox("Degree Type", ["Sci&Tech", "Comm&Mgmt", "Others"])
    degree_p = st.number_input("Degree Percentage", 0.0, 100.0, 60.0)
    
# Additional Academic and Work Experience Details

col3, col4 = st.columns(2)

with col3:
    workex = st.selectbox("Work Experience", ["Yes", "No"])
    etest_p = st.number_input("EmployabilityTest Percentage", 0.0, 100.0, 60.0)
    
with col4:
    specialisation = st.selectbox("MBA Specialisation", ["Mkt&HR", "Mkt&Fin"])
    mba_p = st.number_input("MBA Percentage", 0.0, 100.0, 60.0)
    
# Prepare Student Data for Prediction
student_data = pd.DataFrame({
    'gender': [gender],
    'ssc_p': [ssc_p],
    'ssc_b': [ssc_b],
    'hsc_p': [hsc_p],
    'hsc_b': [hsc_b],
    'hsc_s': [hsc_s],
    'degree_t': [degree_t],
    'degree_p': [degree_p],
    'workex': [workex],
    'etest_p': [etest_p],
    'specialisation': [specialisation],
    'mba_p': [mba_p]
})

# Apply the fitted preprocessing pipeline

student_processed = preprocessor.transform(student_data)

# Generate Placement Predictions

if st.button("Predict Placement"):
    lr_prediction = lr_model.predict(student_processed)[0]
    rf_prediction = rf_model.predict(student_processed)[0]
    
    st.subheader("Placement Prediction Results")
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("Logistic Regression")
        st.success(f"Prediction: {lr_prediction}")
        
    with col2:
        st.write("Random Forest")
        st.success(f"Prediction: {rf_prediction}")
        
