import streamlit as st
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import pickle

st.title("Loan Approval Prediction App")

# Collect user input
gender = st.selectbox("Gender", ["Male", "Female"])
married = st.selectbox("Married", ["Yes", "No"])
dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])
education = st.selectbox("Education", ["Graduate", "Not Graduate"])
self_employed = st.selectbox("Self Employed", ["Yes", "No"])
applicant_income = st.number_input("Applicant Income")
coapplicant_income = st.number_input("Coapplicant Income")
loan_amount = st.number_input("Loan Amount")
loan_term = st.selectbox("Loan Amount Term", [360, 180, 120, 240])
credit_history = st.selectbox("Credit History", [1.0, 0.0])
property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

if st.button("Predict"):
    # Encode values like in training
    input_data = pd.DataFrame({
        'Gender':[1 if gender=='Male' else 0],
        'Married':[1 if married=='Yes' else 0],
        'Dependents':[0 if dependents=='0' else (1 if dependents=='1' else (2 if dependents=='2' else 3))],
        'Education':[0 if education=='Graduate' else 1],
        'Self_Employed':[1 if self_employed=='Yes' else 0],
        'ApplicantIncome':[applicant_income],
        'CoapplicantIncome':[coapplicant_income],
        'LoanAmount':[loan_amount],
        'Loan_Amount_Term':[loan_term],
        'Credit_History':[credit_history],
        'Property_Area':[0 if property_area=='Rural' else (1 if property_area=='Semiurban' else 2)]
    })

    # Load trained model
    model = pickle.load(open("loan_model.pkl", "rb"))
    prediction = model.predict(input_data)[0]
    st.success("✅ Loan Approved" if prediction==1 else "❌ Loan Not Approved")