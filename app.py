import streamlit as st
import pickle

# Load model
model = pickle.load(open("model.pkl", "rb"))

st.set_page_config(page_title="Loan Predictor", page_icon="💰")

st.title("💰 Loan Prediction System")

st.write("Enter customer details:")

# Inputs
age = st.number_input("Age", min_value=18, max_value=100, step=1)
salary = st.number_input("Salary", min_value=1000, step=1000)

# Button
if st.button("Predict"):
    prediction = model.predict([[age, salary]])[0]

    if prediction == 1:
        st.success("✅ Customer is likely to BUY the loan")
    else:
        st.error("❌ Customer is NOT likely to buy the loan")