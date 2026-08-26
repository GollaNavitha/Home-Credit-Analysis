import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Target / Default Analysis",
    page_icon="🎯",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("🎯 Target / Default Analysis")

st.write(
    "Analyze the main TARGET variable."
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

total_customers = len(df)

target_0_customers = (
    df["TARGET"] == 0
).sum()

target_1_customers = (
    df["TARGET"] == 1
).sum()


# Default Rate %
default_rate = (
    target_1_customers
    /
    total_customers
    * 100
)


# Non-Default Rate %
non_default_rate = (
    target_0_customers
    /
    total_customers
    * 100
)


# =====================================================
# KPI CARDS
# =====================================================

st.header("📊 KPI Cards")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "TARGET = 0 Customers",
    f"{target_0_customers:,}"
)

col2.metric(
    "TARGET = 1 Customers",
    f"{target_1_customers:,}"
)

col3.metric(
    "Default Rate %",
    f"{default_rate:.2f}%"
)

col4.metric(
    "Non-Default Rate %",
    f"{non_default_rate:.2f}%"
)


# =====================================================
# TARGET COUNT BAR CHART
# =====================================================

st.header("📊 TARGET Count")

target_count = (
    df["TARGET"]
    .value_counts()
    .reset_index()
)

target_count.columns = [
    "TARGET",
    "Customers"
]

fig_target_count = px.bar(
    target_count,
    x="TARGET",
    y="Customers",
    title="TARGET Count"
)

st.plotly_chart(
    fig_target_count,
    use_container_width=True
)


# =====================================================
# TARGET PERCENTAGE PIE / DONUT CHART
# =====================================================

st.header("🍩 TARGET Percentage")

target_percentage = pd.DataFrame(
    {
        "TARGET": [
            "TARGET = 0",
            "TARGET = 1"
        ],
        "Customers": [
            target_0_customers,
            target_1_customers
        ]
    }
)

fig_target_percentage = px.pie(
    target_percentage,
    names="TARGET",
    values="Customers",
    hole=0.5,
    title="TARGET Percentage"
)

st.plotly_chart(
    fig_target_percentage,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY GENDER
# =====================================================

st.header("👥 Default Rate by Gender")

gender_default_rate = (
    df.groupby("CODE_GENDER")["TARGET"]
    .mean()
    .reset_index()
)

gender_default_rate["Default Rate %"] = (
    gender_default_rate["TARGET"] * 100
)

fig_gender = px.bar(
    gender_default_rate,
    x="CODE_GENDER",
    y="Default Rate %",
    title="Default Rate by Gender"
)

st.plotly_chart(
    fig_gender,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY INCOME TYPE
# =====================================================

st.header("💼 Default Rate by Income Type")

income_default_rate = (
    df.groupby("NAME_INCOME_TYPE")["TARGET"]
    .mean()
    .reset_index()
)

income_default_rate["Default Rate %"] = (
    income_default_rate["TARGET"] * 100
)

fig_income = px.bar(
    income_default_rate,
    x="NAME_INCOME_TYPE",
    y="Default Rate %",
    title="Default Rate by Income Type"
)

st.plotly_chart(
    fig_income,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY EDUCATION
# =====================================================

st.header("🎓 Default Rate by Education")

education_default_rate = (
    df.groupby("NAME_EDUCATION_TYPE")["TARGET"]
    .mean()
    .reset_index()
)

education_default_rate["Default Rate %"] = (
    education_default_rate["TARGET"] * 100
)

fig_education = px.bar(
    education_default_rate,
    x="NAME_EDUCATION_TYPE",
    y="Default Rate %",
    title="Default Rate by Education"
)

st.plotly_chart(
    fig_education,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY CONTRACT TYPE
# =====================================================

st.header("📄 Default Rate by Contract Type")

contract_default_rate = (
    df.groupby("NAME_CONTRACT_TYPE")["TARGET"]
    .mean()
    .reset_index()
)

contract_default_rate["Default Rate %"] = (
    contract_default_rate["TARGET"] * 100
)

fig_contract = px.bar(
    contract_default_rate,
    x="NAME_CONTRACT_TYPE",
    y="Default Rate %",
    title="Default Rate by Contract Type"
)

st.plotly_chart(
    fig_contract,
    use_container_width=True
)