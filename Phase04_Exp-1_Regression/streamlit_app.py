import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt

# -----------------------------
# App Configuration
# -----------------------------
st.set_page_config(
    page_title="HydroYield – Early Yield Forecasting",
    layout="centered"
)

st.title("🌱 HydroYield")
st.subheader("Early Yield Forecasting (Day 14)")
st.markdown(
    """
    This tool predicts **final hydroponic yield** using environmental conditions
    observed by **Day 14**. The model is trained using supervised regression and
    provides explainable results based on key environmental drivers.
    """
)

# -----------------------------
# Load Model
# -----------------------------
from pathlib import Path

@st.cache_resource
def load_model():
    BASE_DIR = Path(__file__).parent
    model_path = BASE_DIR / "rf_yield_model.pkl"
    return joblib.load(model_path)

model = load_model()

# -----------------------------
# User Inputs
# -----------------------------
st.header("🔧 Enter Day-14 Environmental Conditions")

col1, col2 = st.columns(2)

with col1:
    air_temp = st.number_input(
        "Air Temperature (°C)",
        min_value=23.3,
        max_value=66.5,   # model saw this
        value=26.0
    )
    lux = st.number_input(
        "Light Intensity (lux)",
        min_value=23236.0,
        max_value=43715.0,
        value=30000.0
    )
    ph = st.number_input(
        "pH Level",
        min_value=5.76,
        max_value=7.54,
        value=6.0
    )
    water_temp = st.number_input(
        "Water Temperature (°C)",
        min_value=21.47,
        max_value=25.97,
        value=24.0
    )

with col2:
    rh = st.number_input(
        "Relative Humidity (%)",
        min_value=26.1,
        max_value=60.1,
        value=50.0
    )
    ec = st.number_input(
        "EC (mS/cm)",
        min_value=1.69,
        max_value=2.43,
        value=1.9
    )
    tds = st.number_input(
        "TDS (approx)",
        min_value=0.85,
        max_value=1.22,
        value=1.0
    )

st.info(
    "Input ranges are constrained to the values observed during model training. "
    "Predictions outside these ranges may be unreliable due to the non-extrapolative "
    "nature of tree-based models."
)

# -----------------------------
# Prediction
# -----------------------------
if st.button("📈 Predict Final Yield"):
    X_input = pd.DataFrame([{
        "d14_air_temp_mean": air_temp,
        "d14_lux_mean": lux,
        "d14_ph_mean": ph,
        "d14_water_temp_mean": water_temp,
        "d14_rh_mean": rh,
        "d14_ec_mean": ec,
        "d14_tds_mean": tds
    }])

    # 🔑 Ensure correct feature order
    X_input = X_input[model.feature_names_in_]

    prediction = model.predict(X_input)[0]

    st.success(f"🌾 Predicted Final Yield: **{prediction:.2f} g**")

    # -----------------------------
    # Explainability
    # -----------------------------
    st.header("🔍 What Influenced This Prediction?")

    importances = model.feature_importances_
    feature_names = X_input.columns

    fi_df = pd.DataFrame({
        "Feature": feature_names,
        "Importance": importances
    }).sort_values(by="Importance", ascending=False)

    fig, ax = plt.subplots()
    ax.barh(fi_df["Feature"][::-1], fi_df["Importance"][::-1])
    ax.set_xlabel("Importance Score")
    ax.set_title("Feature Importance (Random Forest)")
    st.pyplot(fig)

    st.markdown(
        """
        **Interpretation:**  
        Higher-ranked features contribute more strongly to the predicted yield.
        These factors represent cumulative environmental exposure rather than
        short-term fluctuations.
        """
    )

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.caption(
    "This application is a decision-support tool based on supervised regression. "
    "It does not perform autonomous control or real-time optimisation."
)
