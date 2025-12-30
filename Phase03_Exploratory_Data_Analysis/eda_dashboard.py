# ============================================
# Hydroponic Yield EDA Dashboard
# Phase 03: Exploratory Data Analysis
# ============================================

import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

# --------------------------------------------
# Page config
# --------------------------------------------
st.set_page_config(
    page_title="Hydroponic Yield EDA Dashboard",
    layout="wide"
)

sns.set_style("whitegrid")

# --------------------------------------------
# Data loading
# --------------------------------------------
@st.cache_data
def load_data():
    project_root = Path(__file__).resolve().parents[1]

    base_dir = (
        project_root /
        "Phase02_Data_Preprocessing" /
        "dataset_version_preparation"
    )

    return {
        "V1 (Day 7)": pd.read_csv(base_dir / "dataset_V1.csv"),
        "V2 (Day 14)": pd.read_csv(base_dir / "dataset_V2.csv"),
        "V3 (Day 7 + Day 14)": pd.read_csv(base_dir / "dataset_V3.csv"),
    }

datasets = load_data()

# --------------------------------------------
# Sidebar controls
# --------------------------------------------
st.sidebar.title("Controls")

dataset_name = st.sidebar.selectbox(
    "Select Dataset Version",
    list(datasets.keys()),
    index=2
)

df = datasets[dataset_name]

treatments = sorted(df["treatment"].unique())
replicates = sorted(df["replicate"].unique())

selected_treatments = st.sidebar.multiselect(
    "Treatment",
    treatments,
    default=treatments
)

selected_replicates = st.sidebar.multiselect(
    "Replicate",
    replicates,
    default=replicates
)

df = df[
    df["treatment"].isin(selected_treatments) &
    df["replicate"].isin(selected_replicates)
]

st.sidebar.markdown("---")

time_window = st.sidebar.radio(
    "Environmental Window",
    ["Day 7", "Day 14"],
    index=1
)

if time_window == "Day 7":
    ec_col = "d7_ec_mean"
    ph_col = "d7_ph_mean"
    tds_col = "d7_tds_mean"
else:
    ec_col = "d14_ec_mean"
    ph_col = "d14_ph_mean"
    tds_col = "d14_tds_mean"

# --------------------------------------------
# Title
# --------------------------------------------
st.title("Hydroponic Yield — Exploratory Dashboard")
st.caption(
    "Interactive exploratory analysis of yield and environmental conditions. "
    "This dashboard complements static EDA and does not include modelling results."
)

# --------------------------------------------
# Section 1: Dataset Overview
# --------------------------------------------
st.header("1. Dataset Overview")

col1, col2, col3 = st.columns(3)
col1.metric("Plants", df.shape[0])
col2.metric("Features", df.shape[1])
col3.metric("Dataset", dataset_name)

# --------------------------------------------
# Section 2: Yield Distribution
# --------------------------------------------
st.header("2. Final Yield Distribution")

col1, col2 = st.columns(2)

with col1:
    fig, ax = plt.subplots()
    sns.histplot(df["final_total_weight_g"], bins=25, kde=True, ax=ax)
    ax.set_xlabel("Final Total Weight (g)")
    ax.set_ylabel("Count")
    st.pyplot(fig)

with col2:
    fig, ax = plt.subplots()
    sns.boxplot(
        data=df,
        x="treatment",
        y="final_total_weight_g",
        ax=ax
    )
    ax.set_xlabel("Treatment")
    ax.set_ylabel("Final Total Weight (g)")
    st.pyplot(fig)

# --------------------------------------------
# Section 3: Yield by Replicate
# --------------------------------------------
st.header("3. Yield by Replicate")

fig, ax = plt.subplots(figsize=(10, 4))
sns.boxplot(
    data=df,
    x="replicate",
    y="final_total_weight_g",
    ax=ax
)
ax.set_xlabel("Replicate")
ax.set_ylabel("Final Total Weight (g)")
st.pyplot(fig)

# --------------------------------------------
# Section 4: Environmental Distributions
# --------------------------------------------
st.header(f"4. Environmental Distributions ({time_window})")

col1, col2, col3 = st.columns(3)

with col1:
    fig, ax = plt.subplots()
    sns.histplot(df[ec_col], kde=True, ax=ax)
    ax.set_title("EC")
    st.pyplot(fig)

with col2:
    fig, ax = plt.subplots()
    sns.histplot(df[ph_col], kde=True, ax=ax)
    ax.set_title("pH")
    st.pyplot(fig)

with col3:
    fig, ax = plt.subplots()
    sns.histplot(df[tds_col], kde=True, ax=ax)
    ax.set_title("TDS")
    st.pyplot(fig)

# --------------------------------------------
# Section 5: Environment vs Yield
# --------------------------------------------
st.header(f"5. Environment vs Yield ({time_window})")

col1, col2, col3 = st.columns(3)

with col1:
    fig, ax = plt.subplots()
    sns.scatterplot(
        data=df,
        x=ec_col,
        y="final_total_weight_g",
        ax=ax
    )
    ax.set_xlabel("EC")
    ax.set_ylabel("Yield")
    st.pyplot(fig)

with col2:
    fig, ax = plt.subplots()
    sns.scatterplot(
        data=df,
        x=ph_col,
        y="final_total_weight_g",
        ax=ax
    )
    ax.set_xlabel("pH")
    ax.set_ylabel("Yield")
    st.pyplot(fig)

with col3:
    fig, ax = plt.subplots()
    sns.scatterplot(
        data=df,
        x=tds_col,
        y="final_total_weight_g",
        ax=ax
    )
    ax.set_xlabel("TDS")
    ax.set_ylabel("Yield")
    st.pyplot(fig)

# --------------------------------------------
# Section 6: Correlation Summary (V3 only)
# --------------------------------------------
st.header("6. Correlation Summary")

if "V3" in dataset_name:
    corr_cols = [
        c for c in df.columns
        if c not in ["experiment", "treatment", "replicate", "plant_no"]
    ]

    corr = df[corr_cols].corr()

    fig, ax = plt.subplots(figsize=(12, 8))
    sns.heatmap(
        corr,
        cmap="coolwarm",
        center=0,
        square=True,
        cbar_kws={"shrink": 0.8},
        ax=ax
    )
    st.pyplot(fig)
else:
    st.info("Correlation heatmap is shown only for the combined (V3) dataset.")

# --------------------------------------------
# Footer
# --------------------------------------------
st.markdown("---")
st.caption(
    "Phase 03 EDA Dashboard • No modelling • No train/test • For exploratory analysis only"
)
