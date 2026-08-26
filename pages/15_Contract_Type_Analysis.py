import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Contract Type Analysis",
    page_icon="📄",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("📄 Contract Type Analysis")

st.write(
    "Analyze credit applications according to loan contract type."
)


# =====================================================
# LOAD DATA
# =====================================================

try:
    df = load_data("data/application_train.csv")

except Exception as e:
    st.error(f"Error loading application_train.csv: {e}")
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

cash_loan_data = df[
    df["NAME_CONTRACT_TYPE"] == "Cash loans"
]

revolving_loan_data = df[
    df["NAME_CONTRACT_TYPE"] == "Revolving loans"
]

cash_loan_applications = len(cash_loan_data)

revolving_loan_applications = len(revolving_loan_data)

cash_loan_default_rate = (
    cash_loan_data["TARGET"].mean() * 100
)

revolving_loan_default_rate = (
    revolving_loan_data["TARGET"].mean() * 100
)


# =====================================================
# KPI CARDS
# =====================================================

st.header("📊 KPI Cards")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Cash Loan Applications",
    f"{cash_loan_applications:,}"
)

col2.metric(
    "Revolving Loan Applications",
    f"{revolving_loan_applications:,}"
)

col3.metric(
    "Cash Loan Default Rate",
    f"{cash_loan_default_rate:.2f}%"
)

col4.metric(
    "Revolving Loan Default Rate",
    f"{revolving_loan_default_rate:.2f}%"
)


# =====================================================
# APPLICATIONS BY CONTRACT TYPE
# =====================================================

st.header("📊 Applications by Contract Type")

contract_count = (
    df["NAME_CONTRACT_TYPE"]
    .value_counts()
    .reset_index()
)

contract_count.columns = [
    "Contract Type",
    "Applications"
]

fig_contract_count = px.bar(
    contract_count,
    x="Contract Type",
    y="Applications",
    title="Applications by Contract Type"
)

st.plotly_chart(
    fig_contract_count,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY CONTRACT TYPE
# =====================================================

st.header("📊 Default Rate by Contract Type")

contract_default = (
    df.groupby("NAME_CONTRACT_TYPE")["TARGET"]
    .mean()
    .reset_index()
)

contract_default["Default Rate %"] = (
    contract_default["TARGET"] * 100
)

fig_contract_default = px.bar(
    contract_default,
    x="NAME_CONTRACT_TYPE",
    y="Default Rate %",
    title="Default Rate by Contract Type"
)

st.plotly_chart(
    fig_contract_default,
    use_container_width=True
)


# =====================================================
# AVERAGE CREDIT BY CONTRACT TYPE
# =====================================================

st.header("📊 Average Credit by Contract Type")

contract_credit = (
    df.groupby("NAME_CONTRACT_TYPE")["AMT_CREDIT"]
    .mean()
    .reset_index()
)

fig_contract_credit = px.bar(
    contract_credit,
    x="NAME_CONTRACT_TYPE",
    y="AMT_CREDIT",
    title="Average Credit by Contract Type",
    labels={
        "NAME_CONTRACT_TYPE": "Contract Type",
        "AMT_CREDIT": "Average Credit"
    }
)

st.plotly_chart(
    fig_contract_credit,
    use_container_width=True
)


# =====================================================
# AVERAGE INCOME BY CONTRACT TYPE
# =====================================================

st.header("📊 Average Income by Contract Type")

contract_income = (
    df.groupby("NAME_CONTRACT_TYPE")["AMT_INCOME_TOTAL"]
    .mean()
    .reset_index()
)

fig_contract_income = px.bar(
    contract_income,
    x="NAME_CONTRACT_TYPE",
    y="AMT_INCOME_TOTAL",
    title="Average Income by Contract Type",
    labels={
        "NAME_CONTRACT_TYPE": "Contract Type",
        "AMT_INCOME_TOTAL": "Average Income"
    }
)

st.plotly_chart(
    fig_contract_income,
    use_container_width=True
)


# =====================================================
# AVERAGE ANNUITY BY CONTRACT TYPE
# =====================================================

st.header("📊 Average Annuity by Contract Type")

contract_annuity = (
    df.groupby("NAME_CONTRACT_TYPE")["AMT_ANNUITY"]
    .mean()
    .reset_index()
)

fig_contract_annuity = px.bar(
    contract_annuity,
    x="NAME_CONTRACT_TYPE",
    y="AMT_ANNUITY",
    title="Average Annuity by Contract Type",
    labels={
        "NAME_CONTRACT_TYPE": "Contract Type",
        "AMT_ANNUITY": "Average Annuity"
    }
)

st.plotly_chart(
    fig_contract_annuity,
    use_container_width=True
)


# =====================================================
# CREDIT-TO-INCOME RATIO BY CONTRACT TYPE
# =====================================================

st.header("📊 Credit-to-Income Ratio by Contract Type")

contract_ratio = (
    df.groupby("NAME_CONTRACT_TYPE")["Credit Income Ratio"]
    .mean()
    .reset_index()
)

fig_contract_ratio = px.bar(
    contract_ratio,
    x="NAME_CONTRACT_TYPE",
    y="Credit Income Ratio",
    title="Credit-to-Income Ratio by Contract Type",
    labels={
        "NAME_CONTRACT_TYPE": "Contract Type"
    }
)

st.plotly_chart(
    fig_contract_ratio,
    use_container_width=True
)