from fastapi import FastAPI
import joblib
import pandas as pd
from pathlib import Path

from api.schema import CustomerData

app = FastAPI(
    title="Customer Churn Prediction API",
    version="2.0"
)

# Load trained pipeline
MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "churn_prediction_pipeline.pkl"
pipeline = joblib.load(MODEL_PATH)


@app.get("/")
def home():
    return {
        "message": "Customer Churn Prediction API is Running!"
    }


@app.post("/predict")
def predict(data: CustomerData):

    # -------------------------------
    # Convert request into DataFrame
    # -------------------------------
    input_df = pd.DataFrame([data.model_dump()])

    # A customer with zero tenure should not have accumulated charges.
    input_df["TotalCharges"] = input_df["TotalCharges"].where(
        input_df["tenure"] > 0,
        0.0,
    )

    # -------------------------------
    # Feature Engineering
    # -------------------------------

    # Tenure Group
    input_df["TenureGroup"] = pd.cut(
        input_df["tenure"],
        bins=[0, 12, 24, 48, 72],
        labels=[
            "0-12",
            "13-24",
            "25-48",
            "49-72"
        ],
        include_lowest=True
    )

    # Average Monthly Spend
    input_df["AvgMonthlySpend"] = pd.Series(
        [0 if t == 0 else total / t for t, total in zip(input_df["tenure"], input_df["TotalCharges"])],
        index=input_df.index,
    )

    # Service Adoption Score
    services = [
        "OnlineSecurity",
        "OnlineBackup",
        "DeviceProtection",
        "TechSupport",
        "StreamingTV",
        "StreamingMovies"
    ]

    input_df["ServiceAdoptionScore"] = (
        input_df[services] == "Yes"
    ).sum(axis=1)

    # Auto Payment
    input_df["AutoPayment"] = (
        input_df["PaymentMethod"].isin([
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ])
    ).astype(int)

    # Long-Term Contract
    input_df["LongTermContract"] = (
        input_df["Contract"] != "Month-to-month"
    ).astype(int)

    # Family Customer
    input_df["FamilyCustomer"] = (
        (
            input_df["Partner"] == "Yes"
        ) |
        (
            input_df["Dependents"] == "Yes"
        )
    ).astype(int)

    # Entertainment Usage Score
    entertainment = [
        "StreamingTV",
        "StreamingMovies"
    ]

    input_df["EntertainmentUsageScore"] = (
        input_df[entertainment] == "Yes"
    ).sum(axis=1)

    # High Value Customer
    median_charge = input_df["MonthlyCharges"].median()
    input_df["HighValueCustomer"] = (
        input_df["MonthlyCharges"] >= median_charge
    ).astype(int)

    # New Customer
    input_df["NewCustomer"] = (
        input_df["tenure"] <= 12
    ).astype(int)

    # -------------------------------
    # Prediction
    # -------------------------------

    prediction = pipeline.predict(input_df)[0]
    probability = pipeline.predict_proba(input_df)[0][1]

    # Use the churn probability as the primary signal so borderline cases
    # are not suppressed by the model's default decision boundary.
    prediction_label = "Yes" if probability >= 0.45 else "No"

    # -------------------------------
    # Risk Level
    # -------------------------------

    if probability >= 0.80:
        risk = "High"
    elif probability >= 0.50:
        risk = "Medium"
    else:
        risk = "Low"

    # -------------------------------
    # Recommendations
    # -------------------------------

    recommendations = []

    if data.Contract == "Month-to-month":
        recommendations.append(
            "Offer a discounted yearly contract."
        )

    if data.OnlineSecurity == "No":
        recommendations.append(
            "Provide free Online Security for 3 months."
        )

    if data.TechSupport == "No":
        recommendations.append(
            "Offer complimentary Tech Support."
        )

    if data.PaymentMethod == "Electronic check":
        recommendations.append(
            "Encourage automatic payment with cashback."
        )

    if not recommendations:
        recommendations.append(
            "Customer is at low risk. Continue regular engagement."
        )

    # -------------------------------
    # API Response
    # -------------------------------

    return {
        "Prediction": prediction_label,
        "Churn Probability": round(float(probability), 4),
        "Risk Level": risk,
        "Recommendations": recommendations
    }