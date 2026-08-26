import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Income vs Credit Analysis",
    page_icon="📊",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("📊 Income vs Credit Analysis")

st.write(
    "Determine whether customers are taking loans proportional to their income."
)


# =====================================================
# LOAD DATA
# =====================================================

try:
    df = load_data("data/application_train.csv")

except Exception as e:
    st.error(
        f"Error loading application_train.csv: {e}"
    )
    st.stop()


# =====================================================
# CREDIT-TO-INCOME RATIO
# =====================================================

df["Credit Income Ratio"] = (
    df["AMT_CREDIT"]
    /
    df["AMT_INCOME_TOTAL"]
)


# =====================================================
# RISK GROUPS
# =====================================================

df["Ratio Risk Group"] = pd.cut(
    df["Credit Income Ratio"],
    bins=[
        -float("inf"),
        2,
        4,
        6,
        float("inf")
    ],
    labels=[
        "Low",
        "Moderate",
        "High",
        "Very High"
    ],
    right=False
)


# =====================================================
# KPI CALCULATIONS
# =====================================================

average_ratio = (
    df["Credit Income Ratio"]
    .mean()
)

highest_ratio = (
    df["Credit Income Ratio"]
    .max()
)

high_ratio_customers = df[
    df["Credit Income Ratio"] >= 4
]

default_rate_high_ratio = (
    high_ratio_customers["TARGET"]
    .mean()
    * 100
)


# =====================================================
# KPI CARDS
# =====================================================

st.header("📊 KPI Cards")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Average Credit-to-Income Ratio",
    f"{average_ratio:.2f}"
)

col2.metric(
    "Highest Credit-to-Income Ratio",
    f"{highest_ratio:.2f}"
)

col3.metric(
    "Default Rate for High Ratio Customers",
    f"{default_rate_high_ratio:.2f}%"
)


# =====================================================
# INCOME VS CREDIT SCATTER PLOT
# =====================================================

st.header("📊 Income vs Credit")

fig_income_credit = px.scatter(
    df,
    x="AMT_INCOME_TOTAL",
    y="AMT_CREDIT",
    title="Income vs Credit Scatter Plot",
    labels={
        "AMT_INCOME_TOTAL": "Income",
        "AMT_CREDIT": "Credit"
    }
)

st.plotly_chart(
    fig_income_credit,
    use_container_width=True
)


# =====================================================
# CREDIT / INCOME RATIO DISTRIBUTION
# =====================================================

st.header("📊 Credit/Income Ratio Distribution")

fig_ratio_distribution = px.histogram(
    df,
    x="Credit Income Ratio",
    title="Credit/Income Ratio Distribution"
)

st.plotly_chart(
    fig_ratio_distribution,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE VS CREDIT/INCOME RATIO
# =====================================================

st.header("📊 Default Rate vs Credit/Income Ratio")

ratio_default_rate = (
    df.groupby(
        "Ratio Risk Group",
        observed=False
    )["TARGET"]
    .mean()
    .reset_index()
)

ratio_default_rate["Default Rate %"] = (
    ratio_default_rate["TARGET"] * 100
)

fig_default_ratio = px.bar(
    ratio_default_rate,
    x="Ratio Risk Group",
    y="Default Rate %",
    title="Default Rate vs Credit/Income Ratio"
)

st.plotly_chart(
    fig_default_ratio,
    use_container_width=True
)


# =====================================================
# GENDER-WISE CREDIT/INCOME RATIO
# =====================================================

st.header("📊 Gender-wise Credit/Income Ratio")

gender_ratio = (
    df.groupby("CODE_GENDER")[
        "Credit Income Ratio"
    ]
    .mean()
    .reset_index()
)

fig_gender_ratio = px.bar(
    gender_ratio,
    x="CODE_GENDER",
    y="Credit Income Ratio",
    title="Gender-wise Credit/Income Ratio",
    labels={
        "CODE_GENDER": "Gender"
    }
)

st.plotly_chart(
    fig_gender_ratio,
    use_container_width=True
)


# =====================================================
# EDUCATION-WISE CREDIT/INCOME RATIO
# =====================================================

st.header("📊 Education-wise Credit/Income Ratio")

education_ratio = (
    df.groupby("NAME_EDUCATION_TYPE")[
        "Credit Income Ratio"
    ]
    .mean()
    .reset_index()
)

fig_education_ratio = px.bar(
    education_ratio,
    x="NAME_EDUCATION_TYPE",
    y="Credit Income Ratio",
    title="Education-wise Credit/Income Ratio",
    labels={
        "NAME_EDUCATION_TYPE": "Education"
    }
)

st.plotly_chart(
    fig_education_ratio,
    use_container_width=True
)