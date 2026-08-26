import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Gender Analysis",
    page_icon="👥",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("👥 Gender Analysis")

st.write(
    "Compare credit characteristics across genders."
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

male_applicants = (
    df["CODE_GENDER"] == "M"
).sum()

female_applicants = (
    df["CODE_GENDER"] == "F"
).sum()


male_default_rate = (
    df.loc[
        df["CODE_GENDER"] == "M",
        "TARGET"
    ]
    .mean()
    * 100
)


female_default_rate = (
    df.loc[
        df["CODE_GENDER"] == "F",
        "TARGET"
    ]
    .mean()
    * 100
)


# =====================================================
# KPI CARDS
# =====================================================

st.header("📊 KPI Cards")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Male Applicants",
    f"{male_applicants:,}"
)

col2.metric(
    "Female Applicants",
    f"{female_applicants:,}"
)

col3.metric(
    "Male Default Rate",
    f"{male_default_rate:.2f}%"
)

col4.metric(
    "Female Default Rate",
    f"{female_default_rate:.2f}%"
)


# =====================================================
# APPLICANTS BY GENDER
# =====================================================

st.header("📊 Applicants by Gender")

gender_applicants = (
    df["CODE_GENDER"]
    .value_counts()
    .reset_index()
)

gender_applicants.columns = [
    "Gender",
    "Customers"
]

fig_applicants = px.bar(
    gender_applicants,
    x="Gender",
    y="Customers",
    title="Applicants by Gender"
)

st.plotly_chart(
    fig_applicants,
    use_container_width=True
)


# =====================================================
# DEFAULT CUSTOMERS BY GENDER
# =====================================================

st.header("📊 Default Customers by Gender")

default_customers = (
    df[df["TARGET"] == 1]
    .groupby("CODE_GENDER")
    .size()
    .reset_index(name="Defaults")
)

fig_defaults = px.bar(
    default_customers,
    x="CODE_GENDER",
    y="Defaults",
    title="Default Customers by Gender"
)

st.plotly_chart(
    fig_defaults,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY GENDER
# =====================================================

st.header("📊 Default Rate by Gender")

default_rate_gender = (
    df.groupby("CODE_GENDER")["TARGET"]
    .mean()
    .reset_index()
)

default_rate_gender["Default Rate"] = (
    default_rate_gender["TARGET"] * 100
)

fig_default_rate = px.bar(
    default_rate_gender,
    x="CODE_GENDER",
    y="Default Rate",
    title="Default Rate by Gender"
)

st.plotly_chart(
    fig_default_rate,
    use_container_width=True
)


# =====================================================
# AVERAGE INCOME BY GENDER
# =====================================================

st.header("💰 Average Income by Gender")

average_income = (
    df.groupby("CODE_GENDER")["AMT_INCOME_TOTAL"]
    .mean()
    .reset_index()
)

fig_income = px.bar(
    average_income,
    x="CODE_GENDER",
    y="AMT_INCOME_TOTAL",
    title="Average Income by Gender",
    labels={
        "AMT_INCOME_TOTAL": "Average Income"
    }
)

st.plotly_chart(
    fig_income,
    use_container_width=True
)


# =====================================================
# AVERAGE CREDIT BY GENDER
# =====================================================

st.header("💳 Average Credit by Gender")

average_credit = (
    df.groupby("CODE_GENDER")["AMT_CREDIT"]
    .mean()
    .reset_index()
)

fig_credit = px.bar(
    average_credit,
    x="CODE_GENDER",
    y="AMT_CREDIT",
    title="Average Credit by Gender",
    labels={
        "AMT_CREDIT": "Average Credit"
    }
)

st.plotly_chart(
    fig_credit,
    use_container_width=True
)


# =====================================================
# AVERAGE ANNUITY BY GENDER
# =====================================================

st.header("💵 Average Annuity by Gender")

average_annuity = (
    df.groupby("CODE_GENDER")["AMT_ANNUITY"]
    .mean()
    .reset_index()
)

fig_annuity = px.bar(
    average_annuity,
    x="CODE_GENDER",
    y="AMT_ANNUITY",
    title="Average Annuity by Gender",
    labels={
        "AMT_ANNUITY": "Average Annuity"
    }
)

st.plotly_chart(
    fig_annuity,
    use_container_width=True
)


# =====================================================
# COMPARISON TABLE
# =====================================================

st.header("📋 Gender Comparison Table")

comparison_table = (
    df.groupby("CODE_GENDER")
    .agg(
        Customers=(
            "SK_ID_CURR",
            "count"
        ),

        Defaults=(
            "TARGET",
            "sum"
        ),

        Avg_Income=(
            "AMT_INCOME_TOTAL",
            "mean"
        ),

        Avg_Credit=(
            "AMT_CREDIT",
            "mean"
        )
    )
    .reset_index()
)


comparison_table["Default Rate"] = (
    comparison_table["Defaults"]
    /
    comparison_table["Customers"]
    * 100
)


comparison_table = comparison_table[
    [
        "CODE_GENDER",
        "Customers",
        "Defaults",
        "Default Rate",
        "Avg_Income",
        "Avg_Credit"
    ]
]


comparison_table.columns = [
    "Gender",
    "Customers",
    "Defaults",
    "Default Rate",
    "Avg Income",
    "Avg Credit"
]


comparison_table["Default Rate"] = (
    comparison_table["Default Rate"]
    .round(2)
)

comparison_table["Avg Income"] = (
    comparison_table["Avg Income"]
    .round(2)
)

comparison_table["Avg Credit"] = (
    comparison_table["Avg Credit"]
    .round(2)
)


st.dataframe(
    comparison_table,
    use_container_width=True
)