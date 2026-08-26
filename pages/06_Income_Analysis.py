import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Income Analysis",
    page_icon="💰",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("💰 Income Analysis")

st.write(
    "Understand customer income and its relationship with credit risk."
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
# KPI CALCULATIONS
# =====================================================

total_income = (
    df["AMT_INCOME_TOTAL"].sum()
)

average_income = (
    df["AMT_INCOME_TOTAL"].mean()
)

median_income = (
    df["AMT_INCOME_TOTAL"].median()
)

maximum_income = (
    df["AMT_INCOME_TOTAL"].max()
)

average_income_defaulters = (
    df.loc[
        df["TARGET"] == 1,
        "AMT_INCOME_TOTAL"
    ].mean()
)


# =====================================================
# KPI CARDS
# =====================================================

st.header("📊 KPI Cards")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Total Income",
    f"{total_income:,.2f}"
)

col2.metric(
    "Average Income",
    f"{average_income:,.2f}"
)

col3.metric(
    "Median Income",
    f"{median_income:,.2f}"
)

col4.metric(
    "Maximum Income",
    f"{maximum_income:,.2f}"
)

col5.metric(
    "Average Income of Defaulters",
    f"{average_income_defaulters:,.2f}"
)


# =====================================================
# CREATE INCOME GROUPS
# =====================================================

df["Income Group"] = pd.cut(
    df["AMT_INCOME_TOTAL"],
    bins=[
        0,
        50000,
        100000,
        150000,
        200000,
        300000,
        500000,
        float("inf")
    ],
    labels=[
        "Below 50K",
        "50K–100K",
        "100K–150K",
        "150K–200K",
        "200K–300K",
        "300K–500K",
        "Above 500K"
    ],
    include_lowest=True
)


# =====================================================
# INCOME DISTRIBUTION
# =====================================================

st.header("📊 Income Distribution")

fig_income_distribution = px.histogram(
    df,
    x="AMT_INCOME_TOTAL",
    title="Income Distribution",
    labels={
        "AMT_INCOME_TOTAL": "Income"
    }
)

st.plotly_chart(
    fig_income_distribution,
    use_container_width=True
)


# =====================================================
# CUSTOMERS BY INCOME GROUP
# =====================================================

st.header("📊 Customers by Income Group")

income_group_customers = (
    df["Income Group"]
    .value_counts()
    .sort_index()
    .reset_index()
)

income_group_customers.columns = [
    "Income Group",
    "Customers"
]

fig_income_group = px.bar(
    income_group_customers,
    x="Income Group",
    y="Customers",
    title="Customers by Income Group"
)

st.plotly_chart(
    fig_income_group,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY INCOME GROUP
# =====================================================

st.header("📊 Default Rate by Income Group")

income_group_default = (
    df.groupby(
        "Income Group",
        observed=False
    )["TARGET"]
    .mean()
    .reset_index()
)

income_group_default["Default Rate %"] = (
    income_group_default["TARGET"] * 100
)

fig_default_income = px.bar(
    income_group_default,
    x="Income Group",
    y="Default Rate %",
    title="Default Rate by Income Group"
)

st.plotly_chart(
    fig_default_income,
    use_container_width=True
)


# =====================================================
# INCOME VS CREDIT
# =====================================================

st.header("📊 Income vs Credit")

fig_income_credit = px.scatter(
    df,
    x="AMT_INCOME_TOTAL",
    y="AMT_CREDIT",
    title="Income vs Credit",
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
# INCOME VS ANNUITY
# =====================================================

st.header("📊 Income vs Annuity")

fig_income_annuity = px.scatter(
    df,
    x="AMT_INCOME_TOTAL",
    y="AMT_ANNUITY",
    title="Income vs Annuity",
    labels={
        "AMT_INCOME_TOTAL": "Income",
        "AMT_ANNUITY": "Annuity"
    }
)

st.plotly_chart(
    fig_income_annuity,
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

fig_income_education = px.bar(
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
    fig_income_education,
    use_container_width=True
)


# =====================================================
# INCOME BY OCCUPATION
# =====================================================

st.header("📊 Income by Occupation")

income_occupation = (
    df.groupby("OCCUPATION_TYPE")[
        "AMT_INCOME_TOTAL"
    ]
    .mean()
    .reset_index()
)

fig_income_occupation = px.bar(
    income_occupation,
    x="OCCUPATION_TYPE",
    y="AMT_INCOME_TOTAL",
    title="Income by Occupation",
    labels={
        "OCCUPATION_TYPE": "Occupation",
        "AMT_INCOME_TOTAL": "Average Income"
    }
)

st.plotly_chart(
    fig_income_occupation,
    use_container_width=True
)