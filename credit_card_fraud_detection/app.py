import streamlit as st
import pandas as pd
from src.predict import predict_transaction

st.title("💳 Credit Card Fraud Detection")

st.write("Enter transaction details below:")

columns = [
    'V1','V2','V3','V4','V5','V6','V7','V8','V9','V10',
    'V11','V12','V13','V14','V15','V16','V17','V18','V19',
    'V20','V21','V22','V23','V24','V25','V26','V27','V28','Amount'
]

input_data = {}

for col in columns:
    input_data[col] = st.number_input(col, value=0.0)

if st.button("Predict"):
    pred, prob = predict_transaction(input_data)

    if pred == 1:
        st.error(f"Fraud detected ⚠️ Probability: {prob:.4f}")
    else:
        st.success(f"Legitimate transaction ✅ Probability: {prob:.4f}")