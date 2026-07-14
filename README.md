Customer Churn Prediction System

A complete end-to-end machine learning solution for predicting telecom customer churn using an optimized XGBoost pipeline. The project covers data preprocessing, feature engineering, model training, SHAP explainability, a FastAPI backend, and a Streamlit dashboard.

Project Overview

This project helps businesses identify customers most likely to leave and offers actionable recommendations to reduce churn risk.

Why this project matters

- Predict churn before it happens
- Prioritize retention campaigns
- Support business decisions with data
- Deliver a working ML product with API and dashboard

Objectives

- Predict whether a customer will churn
- Estimate churn probability
- Classify customers by risk level
- Generate business recommendations
- Deploy the model using a REST API
- Provide an interactive dashboard for business users

Business Insights

The project uncovered several important churn drivers:

- Customers on month-to-month contracts are much more likely to churn
- Newer customers are at higher risk than long-tenured customers
- Customers with lower service adoption are more likely to leave
- Customers paying through electronic check show stronger churn signals
- Higher monthly charges are associated with higher churn tendency

These insights were used to engineer meaningful features and build a strong predictive model.

Tech Stack

Core Technologies
- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Optuna
- SHAP

Web and Deployment
- FastAPI
- Streamlit
- Requests

Visualization
- Matplotlib
- Seaborn

Project Structure

```text
PROJECT_1/
├── api/
│   ├── main.py
│   └── schema.py
├── app/
│   └── app.py
├── data/
│   ├── raw/
│   └── processed/
├── models/
│   └── churn_prediction_pipeline.pkl
├── notebook/
│   ├── 01_business.ipynb
│   ├── 02_data_analysis.ipynb
│   ├── 03_feature_engineering.ipynb
│   ├── 04_training_model.ipynb
│   ├── 05_optuna.ipynb
│   ├── 06_model_explainability.ipynb
│   └── 07_save_model.ipynb
├── requirements.txt
└── README.md
```

Machine Learning Pipeline

1. Data Preprocessing
- Missing value handling
- Type conversion
- Feature cleaning
- Encoding and scaling

2. Feature Engineering
Engineered features include:
- TenureGroup
- AvgMonthlySpend
- ServiceAdoptionScore
- AutoPayment
- LongTermContract
- FamilyCustomer
- EntertainmentUsageScore
- HighValueCustomer
- NewCustomer

3. Model Training
Compared multiple models:
- Logistic Regression
- Random Forest
- XGBoost

Final model: XGBoost

4. Hyperparameter Tuning
Optuna was used to optimize the model with strong performance gains.

Model Performance

| Metric | Score |
|--------|-------|
| Accuracy | 0.799 |
| Precision | 0.654 |
| Recall | 0.516 |
| F1 Score | 0.577 |
| ROC-AUC | 0.848 |

Explainability with SHAP

SHAP analysis was used to explain the model's decision-making.

![SHAP summary plot](output.png)

Key insights:
- Long-term contracts reduce churn risk
- Fiber optic customers show higher churn tendency
- Customers without Online Security are more likely to churn
- Electronic check users show higher churn signals
- Longer tenure lowers churn probability

API Backend

The trained model is deployed through FastAPI.

Endpoint
```http
POST /predict
```

Example Response
```json
{
  "Prediction": "Yes",
  "Churn Probability": 0.91,
  "Risk Level": "High",
  "Recommendations": [
    "Offer a discounted yearly contract.",
    "Provide free Online Security for 3 months.",
    "Offer complimentary Tech Support."
  ]
}
```

Interactive Dashboard

The Streamlit dashboard allows users to:
- Enter customer details
- Predict churn in real time
- View churn probability
- View risk level
- Receive retention recommendations

Run the Project

1. Clone the repository
```bash
git clone https://github.com/yourusername/customer-churn-prediction.git
cd PROJECT_1
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Start the backend
```bash
uvicorn api.main:app --host 127.0.0.1 --port 8000
```

4. Start the dashboard
```bash
streamlit run app/app.py
```

Summary

This project is a strong end-to-end machine learning solution that demonstrates:
- Data-driven churn analysis
- Effective feature engineering
- A reliable predictive model
- Deployment through API and dashboard
- Clear business value through explainability and recommendations


# ▶️ Run FastAPI

```bash
uvicorn api.main:app --reload
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

# ▶️ Run Streamlit

```bash
streamlit run app/app.py
```

---

# Business Recommendations

The application provides retention strategies such as:

- Offer discounted long-term contracts.
- Encourage automatic payments.
- Promote Online Security.
- Offer complimentary Tech Support.
- Improve engagement for new customers.

---

#  Future Improvements

- Dockerize the application
- Cloud deployment (Azure/AWS/GCP)
- CI/CD pipeline using GitHub Actions
- User authentication
- Batch prediction support
- Real-time monitoring and logging

---

#  Author

**Anshika Saini**

B.Tech Computer Science Engineering

Machine Learning | Data Science | AI

---

# ⭐ If you found this project useful, consider giving it a star!