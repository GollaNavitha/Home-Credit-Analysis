import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Education Analysis",
    page_icon="🎓",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("🎓 Education Analysis")

st.write(
    "Analyze applicants according to education level."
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
# KPI CALCULATIONS
# =====================================================

most_common_education = (
    df["NAME_EDUCATION_TYPE"]
    .mode()[0]
)


education_income = (
    df.groupby("NAME_EDUCATION_TYPE")[
        "AMT_INCOME_TOTAL"
    ]
    .mean()
)

highest_income_education = (
    education_income.idxmax()
)


education_default_rate = (
    df.groupby("NAME_EDUCATION_TYPE")[
        "TARGET"
    ]
    .mean()
)

lowest_default_education = (
    education_default_rate.idxmin()
)

highest_default_education = (
    education_default_rate.idxmax()
)


# =====================================================
# KPI CARDS
# =====================================================

st.header("📊 KPI Cards")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Most Common Education",
    most_common_education
)

col2.metric(
    "Highest Income Education Group",
    highest_income_education
)

col3.metric(
    "Lowest Default Education Group",
    lowest_default_education
)

col4.metric(
    "Highest Default Education Group",
    highest_default_education
)


# =====================================================
# CUSTOMERS BY EDUCATION
# =====================================================

st.header("📊 Customers by Education")

education_customers = (
    df["NAME_EDUCATION_TYPE"]
    .value_counts()
    .reset_index()
)

education_customers.columns = [
    "Education",
    "Customers"
]

fig_customers = px.bar(
    education_customers,
    x="Education",
    y="Customers",
    title="Customers by Education"
)

st.plotly_chart(
    fig_customers,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY EDUCATION
# =====================================================

st.header("📊 Default Rate by Education")

default_education = (
    df.groupby("NAME_EDUCATION_TYPE")[
        "TARGET"
    ]
    .mean()
    .reset_index()
)

default_education["Default Rate %"] = (
    default_education["TARGET"] * 100
)

fig_default = px.bar(
    default_education,
    x="NAME_EDUCATION_TYPE",
    y="Default Rate %",
    title="Default Rate by Education",
    labels={
        "NAME_EDUCATION_TYPE": "Education"
    }
)

st.plotly_chart(
    fig_default,
    use_container_width=True
)


# =====================================================
# INCOME BY EDUCATION
# =====================================================

st.header("📊 Income by Education")

income_education = (
    df.groupby("NAME_EDUCATION_TYPE")[
        "AMT_INCOME_TOTAL"
    ]
    .mean()
    .reset_index()
)

fig_income = px.bar(
    income_education,
    x="NAME_EDUCATION_TYPE",
    y="AMT_INCOME_TOTAL",
    title="Income by Education",
    labels={
        "NAME_EDUCATION_TYPE": "Education",
        "AMT_INCOME_TOTAL": "Average Income"
    }
)

st.plotly_chart(
    fig_income,
    use_container_width=True
)


# =====================================================
# CREDIT BY EDUCATION
# =====================================================

st.header("📊 Credit by Education")

credit_education = (
    df.groupby("NAME_EDUCATION_TYPE")[
        "AMT_CREDIT"
    ]
    .mean()
    .reset_index()
)

fig_credit = px.bar(
    credit_education,
    x="NAME_EDUCATION_TYPE",
    y="AMT_CREDIT",
    title="Credit by Education",
    labels={
        "NAME_EDUCATION_TYPE": "Education",
        "AMT_CREDIT": "Average Credit"
    }
)

st.plotly_chart(
    fig_credit,
    use_container_width=True
)


# =====================================================
# ANNUITY BY EDUCATION
# =====================================================

st.header("📊 Annuity by Education")

annuity_education = (
    df.groupby("NAME_EDUCATION_TYPE")[
        "AMT_ANNUITY"
    ]
    .mean()
    .reset_index()
)

fig_annuity = px.bar(
    annuity_education,
    x="NAME_EDUCATION_TYPE",
    y="AMT_ANNUITY",
    title="Annuity by Education",
    labels={
        "NAME_EDUCATION_TYPE": "Education",
        "AMT_ANNUITY": "Average Annuity"
    }
)

st.plotly_chart(
    fig_annuity,
    use_container_width=True
)


# =====================================================
# CREDIT-TO-INCOME RATIO BY EDUCATION
# =====================================================

st.header("📊 Credit-to-Income Ratio by Education")

ratio_education = (
    df.groupby("NAME_EDUCATION_TYPE")[
        "Credit Income Ratio"
    ]
    .mean()
    .reset_index()
)

fig_ratio = px.bar(
    ratio_education,
    x="NAME_EDUCATION_TYPE",
    y="Credit Income Ratio",
    title="Credit-to-Income Ratio by Education",
    labels={
        "NAME_EDUCATION_TYPE": "Education"
    }
)

st.plotly_chart(
    fig_ratio,
    use_container_width=True
)