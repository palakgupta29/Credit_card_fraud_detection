import joblib
import pandas as pd

model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")


def predict_transaction(input_data):
    df = pd.DataFrame([input_data])
    df['Amount'] = scaler.transform(df[['Amount']])
    prediction = model.predict(df)[0]
    probability = model.predict_proba(df)[0][1]
    return prediction, probability