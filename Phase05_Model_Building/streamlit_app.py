import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
from pathlib import Path

# -----------------------------
# App Configuration
# -----------------------------
st.set_page_config(
    page_title="HydroYield – Early Yield Intelligence",
    layout="centered"
)

st.title("🌱 HydroYield")
st.subheader("Early-Stage Yield Intelligence (≥ 7 Days)")

st.markdown(
    """
    **HydroYield** is an AIoT decision-support tool that analyses early-stage
    hydroponic environmental conditions to:

    - 📈 **Estimate final yield** (regression)
    - 🏷️ **Categorise yield outcome** (classification)
    - 🧩 **Identify growth patterns** (clustering)

    The system is trained using **Day-7 aggregated environmental data** and
    assumes relative stability during the first week of growth.
    """
)

st.info(
    "Inputs should reflect environmental conditions maintained for **at least 7 days**. "
    "A representative snapshot is treated as a proxy for early-stage cumulative exposure "
    "in controlled NFT hydroponic systems."
)


# -----------------------------
# Load Models
# -----------------------------
@st.cache_resource
def load_models():
    base = Path(__file__).parent
    return {
        "reg": joblib.load(base / "rf_yield_regressor_v1.pkl"),
        "clf": joblib.load(base / "rf_yield_classifier_v1.pkl"),
        "kmeans": joblib.load(base / "kmeans_growth_clusters_v1.pkl"),
        "thresholds": joblib.load(base / "yield_class_thresholds.pkl")
    }


models = load_models()

# -----------------------------
# Cluster Interpretation Map
# -----------------------------
CLUSTER_DESCRIPTIONS = {
    0: {
        "label": "Hot High-Light Dry",
        "desc": (
            "Very high light and air temperature with low humidity. "
            "Plants experience strong transpiration and potential dehydration stress."
        ),
        "typical_pattern": (
            "Air ~58°C, Water ~25.5°C, pH ~6.2, EC ~1.85, "
            "Lux ~55k, RH ~25%"
        ),
        "recommended_focus": (
            "Increase humidity, reduce heat load, and ensure sufficient water uptake. "
            "Watch for wilting or nutrient transport stress."
        )
    },

    1: {
        "label": "Low-Light Nutrient Heavy",
        "desc": (
            "Low light intensity combined with high EC and TDS. "
            "Plants receive more nutrients than they can metabolize."
        ),
        "typical_pattern": (
            "Air ~67°C, Water ~22.5°C, pH ~7.3, EC ~2.24, "
            "Lux ~22k, TDS ~1.12"
        ),
        "recommended_focus": (
            "Increase light exposure or reduce EC to prevent salt stress "
            "and slow, inefficient growth."
        )
    },

    2: {
        "label": "Humid Balanced Growth",
        "desc": (
            "High humidity with moderate temperature and balanced nutrients. "
            "This creates efficient transpiration and stable nutrient uptake."
        ),
        "typical_pattern": (
            "Air ~24°C, Water ~23.7°C, pH ~6.0, EC ~1.95, "
            "Lux ~48k, RH ~57%"
        ),
        "recommended_focus": (
            "Maintain this state. This cluster is closest to optimal "
            "growth conditions and high yield potential."
        )
    },

    3: {
        "label": "Over-Driven High-Input",
        "desc": (
            "High light, high nutrients, and high heat with low humidity. "
            "Plants are pushed hard but are vulnerable to stress and burnout."
        ),
        "typical_pattern": (
            "Air ~58°C, Water ~26.3°C, pH ~6.2, EC ~2.17, "
            "Lux ~55k, RH ~25%"
        ),
        "recommended_focus": (
            "Reduce EC and light intensity or increase humidity to prevent "
            "long-term stress and inconsistent yield."
        )
    },
}

# -----------------------------
# User Inputs
# -----------------------------
st.header("🔧 Enter Early-Stage Environmental Conditions (≥ 7 Days)")

col1, col2 = st.columns(2)

with col1:
    air_temp = st.number_input(
        "Air Temperature (°C)",
        min_value=23.3,
        max_value=66.5,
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
        "TDS (approx.)",
        min_value=0.85,
        max_value=1.22,
        value=1.0
    )

st.warning(
    "Input ranges are constrained to values observed during training. "
    "Predictions outside these ranges may be unreliable due to the "
    "non-extrapolative nature of tree-based models."
)

# -----------------------------
# Prediction
# -----------------------------
if st.button("📊 Analyse Early-Stage Conditions"):
    X_input = pd.DataFrame([{
        "d7_air_temp_mean": air_temp,
        "d7_lux_mean": lux,
        "d7_ph_mean": ph,
        "d7_water_temp_mean": water_temp,
        "d7_rh_mean": rh,
        "d7_ec_mean": ec,
        "d7_tds_mean": tds
    }])

    # Ensure correct feature order
    X_input = X_input[models["reg"].feature_names_in_]

    # --- Regression ---
    yield_pred = models["reg"].predict(X_input)[0]

    # --- Classification ---
    yield_class = models["clf"].predict(X_input)[0]

    # --- Clustering ---
    cluster_id = models["kmeans"].predict(X_input)[0]

    st.success(f"🌾 Estimated Final Yield: **{yield_pred:.2f} g**")
    st.info(f"🏷️ Yield Category: **{yield_class}**")

    cluster_info = CLUSTER_DESCRIPTIONS.get(cluster_id)

    st.warning(f"🧩 **Cluster {cluster_id}: {cluster_info['label']}**")
    st.write(cluster_info["desc"])


    # -----------------------------
    # Explainability (Regression)
    # -----------------------------
    st.header("🔍 Key Factors Influencing Yield Prediction")

    importances = models["reg"].feature_importances_
    feature_names = X_input.columns

    fi_df = pd.DataFrame({
        "Feature": feature_names,
        "Importance": importances
    }).sort_values(by="Importance", ascending=False)

    fig, ax = plt.subplots()
    ax.barh(fi_df["Feature"][::-1], fi_df["Importance"][::-1])
    ax.set_xlabel("Importance Score")
    ax.set_title("Feature Importance (Random Forest Regressor)")
    st.pyplot(fig)

    st.markdown(
        """
        **Interpretation:**  
        Higher-ranked features contribute more strongly to the estimated yield.
        These variables represent **cumulative early-stage exposure**, rather than
        short-term fluctuations.
        """
    )

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.caption(
    "HydroYield is an AI-assisted decision-support tool for early-stage hydroponic analysis. "
    "It does not perform autonomous control, optimisation, or real-time actuation."
)
