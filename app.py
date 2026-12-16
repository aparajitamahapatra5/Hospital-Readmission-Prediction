import streamlit as st
import joblib
import pandas as pd

# Load the model
model = joblib.load("Hospital_Readmission.pkl")

st.title("🏥 Hospital Readmission Prediction System")

st.write("Enter the patient's details below.")

# Numeric inputs
age = st.number_input("Age", min_value=0, max_value=100, value=50)

admission_type_id = st.number_input("Admission Type ID", min_value=1, value=1)

discharge_disposition_id = st.number_input("Discharge Disposition ID", min_value=1, value=1)

admission_source_id = st.number_input("Admission Source ID", min_value=1, value=1)

time_in_hospital = st.number_input("Time in Hospital", min_value=1, value=3)

num_lab_procedures = st.number_input("Number of Lab Procedures", min_value=0, value=40)

num_procedures = st.number_input("Number of Procedures", min_value=0, value=1)

num_medications = st.number_input("Number of Medications", min_value=0, value=10)

number_outpatient = st.number_input("Number of Outpatient Visits", min_value=0, value=0)

number_emergency = st.number_input("Number of Emergency Visits", min_value=0, value=0)

number_inpatient = st.number_input("Number of Inpatient Visits", min_value=0, value=0)

number_diagnoses = st.number_input("Number of Diagnoses", min_value=1, value=5)

st.success("Numeric inputs added successfully!")
# Categorical Inputs

race = st.selectbox("Race", [0, 1, 2, 3, 4, 5])

gender = st.selectbox("Gender", [0, 1, 2])

metformin = st.selectbox("Metformin", [0, 1, 2, 3])

repaglinide = st.selectbox("Repaglinide", [0, 1, 2, 3])

nateglinide = st.selectbox("Nateglinide", [0, 1, 2, 3])

chlorpropamide = st.selectbox("Chlorpropamide", [0, 1, 2, 3])

glimepiride = st.selectbox("Glimepiride", [0, 1, 2, 3])

glipizide = st.selectbox("Glipizide", [0, 1, 2, 3])

glyburide = st.selectbox("Glyburide", [0, 1, 2, 3])

pioglitazone = st.selectbox("Pioglitazone", [0, 1, 2, 3])

rosiglitazone = st.selectbox("Rosiglitazone", [0, 1, 2, 3])

acarbose = st.selectbox("Acarbose", [0, 1, 2, 3])

miglitol = st.selectbox("Miglitol", [0, 1, 2, 3])

tolazamide = st.selectbox("Tolazamide", [0, 1, 2])

insulin = st.selectbox("Insulin", [0, 1, 2, 3])

change = st.selectbox("Change", [0, 1])

diabetesMed = st.selectbox("Diabetes Medication", [0, 1])
if st.button("Predict"):

    input_data = [[
        race,
        gender,
        age,
        admission_type_id,
        discharge_disposition_id,
        admission_source_id,
        time_in_hospital,
        num_lab_procedures,
        num_procedures,
        num_medications,
        number_outpatient,
        number_emergency,
        number_inpatient,
        number_diagnoses,
        metformin,
        repaglinide,
        nateglinide,
        chlorpropamide,
        glimepiride,
        glipizide,
        glyburide,
        pioglitazone,
        rosiglitazone,
        acarbose,
        miglitol,
        tolazamide,
        insulin,
        change,
        diabetesMed
    ]]

    input_df = pd.DataFrame(input_data, columns=[
        "race", "gender", "age", "admission_type_id",
        "discharge_disposition_id", "admission_source_id",
        "time_in_hospital", "num_lab_procedures",
        "num_procedures", "num_medications",
        "number_outpatient", "number_emergency",
        "number_inpatient", "number_diagnoses",
        "metformin", "repaglinide", "nateglinide",
        "chlorpropamide", "glimepiride", "glipizide",
        "glyburide", "pioglitazone", "rosiglitazone",
        "acarbose", "miglitol", "tolazamide",
        "insulin", "change", "diabetesMed"
    ])

    prediction = model.predict(input_df)

    if prediction[0] == 0:
        st.error("🔴 Readmission possible  within 30 days")

    elif prediction[0] == 1:
        st.warning("🟠 Readmission after 30 days")

    else:
        st.success("🟢 No Readmission")
