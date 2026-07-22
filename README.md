# 💳 Credit Card Fraud Detection

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange)
![Flask](https://img.shields.io/badge/Flask-Web%20App-black)
![License](https://img.shields.io/badge/License-MIT-green)

## 📌 Overview

This project builds a machine learning solution to detect fraudulent credit card transactions. Since fraud datasets are highly imbalanced, the project applies resampling techniques before training models and evaluates them using metrics suitable for imbalanced classification.

---

## 🎯 Problem Statement

Detect fraudulent credit card transactions while minimizing missed fraud cases (false negatives) and maintaining good overall performance.

---

## 📂 Dataset

- **Source:** Kaggle Credit Card Fraud Detection Dataset
- **Records:** 284,807 transactions
- **Features:** Time, Amount, V1–V28 (PCA-transformed)
- **Target**
  - `0` → Genuine
  - `1` → Fraud

---

## ✨ Features

- Exploratory Data Analysis
- Data preprocessing
- Class imbalance handling using **SMOTETomek**
- Logistic Regression baseline
- Random Forest classifier
- Threshold tuning
- ROC-AUC evaluation
- Confusion Matrix
- Flask web application for predictions

---

## 🛠 Tech Stack

- Python
- Pandas
- NumPy
- Scikit-Learn
- Imbalanced-Learn
- Matplotlib
- Seaborn
- Flask
- Joblib

---

# 🔄 Project Workflow

```text
Credit Card Dataset
        │
        ▼
Data Cleaning
        │
        ▼
Exploratory Data Analysis
        │
        ▼
Train-Test Split
        │
        ▼
SMOTETomek
        │
        ▼
Model Training
 ├── Logistic Regression
 └── Random Forest
        │
        ▼
Threshold Tuning
        │
        ▼
Model Evaluation
 ├── ROC-AUC
 ├── Precision
 ├── Recall
 ├── F1 Score
 └── Confusion Matrix
        │
        ▼
Save Model (Joblib)
        │
        ▼
Flask Web Application
        │
        ▼
Fraud Prediction
```

---

## 📁 Project Structure

```text
Credit_card_fraud_detection/
│
├── Credit_card_fraud_detection.ipynb
├── app.py
├── model.pkl
├── requirements.txt
├── templates/
│   └── home.html
├── data
│   └──sample.csv
└── README.md
```

---

## ⚙️ Installation

```bash
git clone https://github.com/shubhamsadafule72/Credit_card_fraud_detection.git

cd Credit_card_fraud_detection

pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
python app.py
```

Open:

```
http://127.0.0.1:5000
```

---

## 📊 Model Evaluation

The models are evaluated using:

- ROC-AUC Score
- Precision
- Recall
- F1 Score
- Confusion Matrix

Random Forest trained on the balanced dataset provides the best overall performance in this project.

---

## 🚀 Future Improvements

- XGBoost / LightGBM
- Hyperparameter tuning
- Cross-validation
- Precision-Recall Curve
- SHAP Explainability
- Docker
- CI/CD
- Cloud deployment
- MLflow

---

## 👨‍💻 Author

**Shubham Sadafule**

GitHub: https://github.com/shubhamsadafule72

---

⭐ If you found this project useful, consider giving it a star.
