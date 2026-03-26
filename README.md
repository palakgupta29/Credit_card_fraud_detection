# Credit Card Fraud Detection

## Overview
This project uses machine learning to detect fraudulent credit card transactions and provides a Streamlit web interface.

## Features
- Data preprocessing
- Random Forest classifier
- Model saving with joblib
- Real-time prediction via web app

## Folder Structure
```
credit-card-fraud-detection/
│
├── data/creditcard.csv
├── src/
│   ├── train.py
│   ├── preprocess.py
│   └── predict.py
├── app.py
├── requirements.txt
└── README.md
```

## How to Run

### Train Model
```
python src/train.py
```

### Launch Web App
```
streamlit run app.py
```