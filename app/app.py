import streamlit as st
import requests


st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="",
    layout="wide",
)

st.markdown(
    """
    <style>
        :root {
            color-scheme: dark;
        }
        .app-header {
            background: linear-gradient(135deg, #1d4ed8, #7c3aed 70%, #2563eb);
            padding: 1.25rem 1.4rem;
            border-radius: 20px;
            margin-bottom: 1rem;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.16);
        }
        .app-header h1 {
            margin: 0;
            color: white;
            font-size: 2rem;
        }
        .app-header p {
            margin: 0.35rem 0 0;
            color: #e2e8f0;
            font-size: 1rem;
        }
        .card {
            background: linear-gradient(145deg, #ffffff, #f8fafc);
            border: 1px solid #e2e8f0;
            border-radius: 16px;
            padding: 1rem 1.15rem;
            box-shadow: 0 10px 25px rgba(15, 23, 42, 0.06);
            margin-bottom: 1rem;
        }
        .card-title {
            font-size: 0.82rem;
            color: #64748b;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }
        .card-value {
            font-size: 1.3rem;
            color: #0f172a;
            font-weight: 700;
            margin-top: 0.3rem;
        }
        .result-card {
            padding: 1.15rem;
            border-radius: 18px;
            background: linear-gradient(135deg, #eff6ff, #f8fafc);
            border: 1px solid #bfdbfe;
            margin-top: 0.5rem;
            margin-bottom: 0.9rem;
        }
        .risk-high { color: #dc2626; font-weight: 700; font-size: 1.2rem; }
        .risk-medium { color: #d97706; font-weight: 700; font-size: 1.2rem; }
        .risk-low { color: #16a34a; font-weight: 700; font-size: 1.2rem; }
        .stButton > button {
            background: linear-gradient(90deg, #2563eb, #8b5cf6);
            color: white;
            border: none;
            border-radius: 999px;
            padding: 0.6rem 1rem;
            font-weight: 700;
        }
        .stButton > button:hover {
            opacity: 0.95;
            transform: translateY(-1px);
        }
        .sidebar .block-container {
            padding-top: 1rem;
        }
        .sidebar-section {
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            border-radius: 14px;
            padding: 0.8rem;
            margin-bottom: 0.8rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


st.markdown(
    """
    <div class="app-header">
        <h1>Churn Risk Intelligence</h1>
        <p>Estimate churn likelihood and surface retention actions for each customer profile.</p>
    </div>
    """,
    unsafe_allow_html=True,
)


def render_metric_card(title, value, icon=""):
    st.markdown(
        f"""
        <div class="card">
            <div class="card-title">{icon} {title}</div>
            <div class="card-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


col1, col2, col3 = st.columns(3)
with col1:
    render_metric_card("Model", "XGBoost")
with col2:
    render_metric_card("Use case", "Retention planning")
with col3:
    render_metric_card("Output", "Risk + actions")


st.sidebar.header("Customer Profile")
st.sidebar.markdown("Adjust the details below to evaluate churn risk.")
st.sidebar.markdown("<div class='sidebar-section'>", unsafe_allow_html=True)

# ----------------------------
# Customer Details
# ----------------------------

gender = st.sidebar.selectbox("Gender", ["Male", "Female"])

SeniorCitizen = st.sidebar.selectbox(
    "Senior Citizen",
    [0, 1],
    format_func=lambda x: "Yes" if x == 1 else "No",
)

Partner = st.sidebar.selectbox("Partner", ["Yes", "No"])
Dependents = st.sidebar.selectbox("Dependents", ["Yes", "No"])

tenure = st.sidebar.slider("Tenure (Months)", 0, 72, 12)

PhoneService = st.sidebar.selectbox("Phone Service", ["Yes", "No"])
MultipleLines = st.sidebar.selectbox("Multiple Lines", ["Yes", "No", "No phone service"])
InternetService = st.sidebar.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
OnlineSecurity = st.sidebar.selectbox("Online Security", ["Yes", "No", "No internet service"])
OnlineBackup = st.sidebar.selectbox("Online Backup", ["Yes", "No", "No internet service"])
DeviceProtection = st.sidebar.selectbox("Device Protection", ["Yes", "No", "No internet service"])
TechSupport = st.sidebar.selectbox("Tech Support", ["Yes", "No", "No internet service"])
StreamingTV = st.sidebar.selectbox("Streaming TV", ["Yes", "No", "No internet service"])
StreamingMovies = st.sidebar.selectbox("Streaming Movies", ["Yes", "No", "No internet service"])
Contract = st.sidebar.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
PaperlessBilling = st.sidebar.selectbox("Paperless Billing", ["Yes", "No"])
PaymentMethod = st.sidebar.selectbox(
    "Payment Method",
    [
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)",
    ],
)

MonthlyCharges = st.sidebar.number_input("Monthly Charges", min_value=0.0, value=70.0)
TotalCharges = st.sidebar.number_input("Total Charges", min_value=0.0, value=0.0)
st.sidebar.caption("For a new customer with 0 months of tenure, Total Charges is typically 0.")

st.sidebar.markdown("</div>", unsafe_allow_html=True)
st.sidebar.markdown("---")

# ----------------------------
# Predict Button
# ----------------------------

if st.sidebar.button("Predict Churn", use_container_width=True):
    payload = {
        "gender": gender,
        "SeniorCitizen": SeniorCitizen,
        "Partner": Partner,
        "Dependents": Dependents,
        "tenure": tenure,
        "PhoneService": PhoneService,
        "MultipleLines": MultipleLines,
        "InternetService": InternetService,
        "OnlineSecurity": OnlineSecurity,
        "OnlineBackup": OnlineBackup,
        "DeviceProtection": DeviceProtection,
        "TechSupport": TechSupport,
        "StreamingTV": StreamingTV,
        "StreamingMovies": StreamingMovies,
        "Contract": Contract,
        "PaperlessBilling": PaperlessBilling,
        "PaymentMethod": PaymentMethod,
        "MonthlyCharges": MonthlyCharges,
        "TotalCharges": TotalCharges,
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=payload,
            timeout=10,
        )
        response.raise_for_status()
        result = response.json()

        st.success("Prediction completed successfully.")

        st.markdown(
            f"""
            <div class="result-card">
                <div class="card-title">Current model output</div>
                <div class="card-value">{result['Prediction']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            render_metric_card("Prediction", result["Prediction"])

        with col2:
            render_metric_card(
                "Churn Probability",
                f'{result["Churn Probability"] * 100:.2f}%',
                "",
            )

        with col3:
            risk = result["Risk Level"]
            if risk == "High":
                st.markdown(
                    "<div class='card'><div class='card-title'>Risk level</div><div class='risk-high'>High Risk</div></div>",
                    unsafe_allow_html=True,
                )
            elif risk == "Medium":
                st.markdown(
                    "<div class='card'><div class='card-title'>Risk level</div><div class='risk-medium'>Medium Risk</div></div>",
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    "<div class='card'><div class='card-title'>Risk level</div><div class='risk-low'>Low Risk</div></div>",
                    unsafe_allow_html=True,
                )

        st.subheader("Recommended actions")
        for rec in result["Recommendations"]:
            st.markdown(f"- {rec}")

    except requests.RequestException as e:
        st.error("Unable to connect to the FastAPI server.")
        st.write(e)
    except Exception as e:
        st.error("Prediction failed.")
        st.write(e)
else:
    st.info("Fill in the profile on the left and click Predict Churn to inspect risk and recommendations.")