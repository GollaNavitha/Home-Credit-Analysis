import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Credit Amount Analysis",
    page_icon="💳",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("💳 Credit Amount Analysis")

st.write(
    "Analyze the amount of credit requested by applicants."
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

total_credit = df["AMT_CREDIT"].sum()

average_credit = df["AMT_CREDIT"].mean()

median_credit = df["AMT_CREDIT"].median()

maximum_credit = df["AMT_CREDIT"].max()

minimum_credit = df["AMT_CREDIT"].min()


# =====================================================
# KPI CARDS
# =====================================================

st.header("📊 KPI Cards")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Total Credit",
    f"{total_credit:,.2f}"
)

col2.metric(
    "Average Credit",
    f"{average_credit:,.2f}"
)

col3.metric(
    "Median Credit",
    f"{median_credit:,.2f}"
)

col4.metric(
    "Maximum Credit",
    f"{maximum_credit:,.2f}"
)

col5.metric(
    "Minimum Credit",
    f"{minimum_credit:,.2f}"
)


# =====================================================
# CREATE CREDIT GROUPS
# =====================================================

df["Credit Group"] = pd.cut(
    df["AMT_CREDIT"],
    bins=[
        0,
        100000,
        300000,
        500000,
        700000,
        1000000,
        float("inf")
    ],
    labels=[
        "Below 100K",
        "100K–300K",
        "300K–500K",
        "500K–700K",
        "700K–1M",
        "Above 1M"
    ],
    include_lowest=True
)


# =====================================================
# CREDIT AMOUNT DISTRIBUTION
# =====================================================

st.header("📊 Credit Amount Distribution")

fig_credit_distribution = px.histogram(
    df,
    x="AMT_CREDIT",
    title="Credit Amount Distribution",
    labels={
        "AMT_CREDIT": "Credit Amount"
    }
)

st.plotly_chart(
    fig_credit_distribution,
    use_container_width=True
)


# =====================================================
# CREDIT AMOUNT BY TARGET
# =====================================================

st.header("📊 Credit Amount by TARGET")

fig_credit_target = px.box(
    df,
    x="TARGET",
    y="AMT_CREDIT",
    title="Credit Amount by TARGET",
    labels={
        "TARGET": "TARGET",
        "AMT_CREDIT": "Credit Amount"
    }
)

st.plotly_chart(
    fig_credit_target,
    use_container_width=True
)


# =====================================================
# AVERAGE CREDIT BY GENDER
# =====================================================

st.header("📊 Average Credit by Gender")

credit_gender = (
    df.groupby("CODE_GENDER")["AMT_CREDIT"]
    .mean()
    .reset_index()
)

fig_credit_gender = px.bar(
    credit_gender,
    x="CODE_GENDER",
    y="AMT_CREDIT",
    title="Average Credit by Gender",
    labels={
        "CODE_GENDER": "Gender",
        "AMT_CREDIT": "Average Credit"
    }
)

st.plotly_chart(
    fig_credit_gender,
    use_container_width=True
)


# =====================================================
# CREDIT BY INCOME TYPE
# =====================================================

st.header("📊 Credit by Income Type")

credit_income_type = (
    df.groupby("NAME_INCOME_TYPE")["AMT_CREDIT"]
    .mean()
    .reset_index()
)

fig_credit_income = px.bar(
    credit_income_type,
    x="NAME_INCOME_TYPE",
    y="AMT_CREDIT",
    title="Credit by Income Type",
    labels={
        "NAME_INCOME_TYPE": "Income Type",
        "AMT_CREDIT": "Average Credit"
    }
)

st.plotly_chart(
    fig_credit_income,
    use_container_width=True
)


# =====================================================
# CREDIT BY EDUCATION
# =====================================================

st.header("📊 Credit by Education")

credit_education = (
    df.groupby("NAME_EDUCATION_TYPE")["AMT_CREDIT"]
    .mean()
    .reset_index()
)

fig_credit_education = px.bar(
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
    fig_credit_education,
    use_container_width=True
)


# =====================================================
# CREDIT BY CONTRACT TYPE
# =====================================================

st.header("📊 Credit by Contract Type")

credit_contract = (
    df.groupby("NAME_CONTRACT_TYPE")["AMT_CREDIT"]
    .mean()
    .reset_index()
)

fig_credit_contract = px.bar(
    credit_contract,
    x="NAME_CONTRACT_TYPE",
    y="AMT_CREDIT",
    title="Credit by Contract Type",
    labels={
        "NAME_CONTRACT_TYPE": "Contract Type",
        "AMT_CREDIT": "Average Credit"
    }
)

st.plotly_chart(
    fig_credit_contract,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY CREDIT RANGE
# =====================================================

st.header("📊 Default Rate by Credit Range")

credit_default_rate = (
    df.groupby(
        "Credit Group",
        observed=False
    )["TARGET"]
    .mean()
    .reset_index()
)

credit_default_rate["Default Rate %"] = (
    credit_default_rate["TARGET"] * 100
)

fig_default_credit = px.bar(
    credit_default_rate,
    x="Credit Group",
    y="Default Rate %",
    title="Default Rate by Credit Range",
    labels={
        "Credit Group": "Credit Range",
        "Default Rate %": "Default Rate %"
    }
)

st.plotly_chart(
    fig_default_credit,
    use_container_width=True
)