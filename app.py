# Streamlit app: predicts the probability that a bank customer will leave
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Bank Churn Predictor", page_icon="🏦")


@st.cache_resource
def load_model():
    return joblib.load("churn_model.joblib")


saved = load_model()

st.title("🏦 Bank Customer Churn Predictor")
st.write("Enter the customer's details to estimate the probability of leaving the bank.")

left, right = st.columns(2)
with left:
    geography = st.selectbox("Country", ["France", "Germany", "Spain"])
    gender = st.selectbox("Gender", ["Female", "Male"])
    age = st.slider("Age", 18, 92, 38)
    tenure = st.slider("Tenure (years with the bank)", 0, 10, 5)
    credit_score = st.slider("Credit score", 350, 850, 650)
with right:
    balance = st.number_input("Balance", min_value=0.0, value=0.0, step=1000.0)
    salary = st.number_input("Estimated salary", min_value=0.0, value=110000.0, step=1000.0)
    products = st.selectbox("Number of products", [1, 2, 3, 4], index=1)
    has_card = st.checkbox("Has a credit card", value=True)
    is_active = st.checkbox("Active member", value=True)

if st.button("Predict", type="primary"):
    row = {
        "CreditScore": credit_score,
        "Age": age,
        "Tenure": tenure,
        "Balance": balance,
        "NumOfProducts": products,
        "HasCrCard": int(has_card),
        "IsActiveMember": int(is_active),
        "EstimatedSalary": salary,
        f"Geography_{geography}": 1,
        f"Gender_{gender}": 1,
    }
    # same columns, in the same order, as in training
    X = pd.DataFrame([row]).reindex(columns=saved["columns"], fill_value=0)
    probability = saved["model"].predict_proba(X)[0, 1]

    st.metric("Churn probability", f"{probability:.1%}")
    st.progress(float(probability))
    if probability > 0.7:
        st.error("High risk")
    elif probability > 0.4:
        st.warning("Medium risk")
    else:
        st.success("Low risk")
