# 💳 Credit Card Fraud Detection

> Detecting fraudulent credit card transactions using Machine Learning to enhance financial security and minimize fraudulent activities.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?style=for-the-badge&logo=scikitlearn)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas)
![NumPy](https://img.shields.io/badge/NumPy-Numerical%20Computing-013243?style=for-the-badge&logo=numpy)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

---

## 📌 Overview

Credit card fraud has become a major challenge for financial institutions due to the increasing number of digital transactions.

This project builds a **Machine Learning classification model** capable of distinguishing **fraudulent** and **legitimate** transactions by learning hidden patterns from historical transaction data.

The workflow includes:

- Data Preprocessing
- Exploratory Data Analysis (EDA)
- Handling Class Imbalance
- Model Training
- Model Evaluation
- Fraud Prediction

---

## 🚀 Features

✅ Clean and preprocess transaction data

✅ Perform Exploratory Data Analysis (EDA)

✅ Handle highly imbalanced datasets

✅ Train Machine Learning classification models

✅ Evaluate models using multiple performance metrics

✅ Predict fraudulent transactions

---

## 📂 Project Structure

```
Credit_card_fraud_detection/
│
├── Credit_card_fraud_detection.ipynb
├── creditcard.csv
├── requirements.txt
├── README.md
└── images/
```

---

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn

---

## 📊 Dataset

The project uses the **Credit Card Fraud Detection Dataset**, containing anonymized transaction records.

Features include:

- Time
- V1 – V28 (PCA transformed features)
- Amount
- Class

Target Variable:

- **0 → Legitimate Transaction**
- **1 → Fraudulent Transaction**

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/palakgupta29/Credit_card_fraud_detection.git
```

### Navigate to the project

```bash
cd Credit_card_fraud_detection
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open:

```
Credit_card_fraud_detection.ipynb
```

Run all cells sequentially.

---

## 📈 Machine Learning Workflow

1. Import Libraries
2. Load Dataset
3. Data Cleaning
4. Exploratory Data Analysis
5. Handle Class Imbalance
6. Split Train/Test Data
7. Train Machine Learning Model
8. Evaluate Performance
9. Predict Fraudulent Transactions

---

## 📊 Evaluation Metrics

The model is evaluated using:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix
- ROC-AUC Score

---

## 📷 Sample Workflow

```
Load Dataset
      │
      ▼
Data Cleaning
      │
      ▼
EDA & Visualization
      │
      ▼
Feature Selection
      │
      ▼
Train/Test Split
      │
      ▼
Model Training
      │
      ▼
Evaluation
      │
      ▼
Fraud Prediction
```

---

## 🎯 Future Improvements

- Deploy using Streamlit
- Hyperparameter Tuning
- XGBoost & LightGBM Implementation
- Deep Learning Models
- Real-time Fraud Detection API

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit changes

```bash
git commit -m "Added new feature"
```

4. Push

```bash
git push origin feature-name
```

5. Open a Pull Request

---

## 👩‍💻 Author

**Palak Gupta**

📧 Email: guptapalak1432@gmail.com

🔗 GitHub: https://github.com/palakgupta29

---

## ⭐ Support

If you found this project useful,

🌟 Star this repository

🍴 Fork it

📢 Share it with others!

---

> "Machine Learning empowers financial systems to detect fraud before it becomes a loss."
