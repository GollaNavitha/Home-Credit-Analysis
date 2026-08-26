import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Age Analysis",
    page_icon="🎂",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("🎂 Age Analysis")

st.write(
    "Analyze the relationship between age and credit risk."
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
# CREATE AGE
# Age = abs(DAYS_BIRTH) / 365
# =====================================================

df["AGE"] = (
    df["DAYS_BIRTH"].abs() / 365
).round(2)


# =====================================================
# CREATE AGE GROUPS
# =====================================================

df["Age Group"] = pd.cut(
    df["AGE"],
    bins=[
        18,
        25,
        30,
        35,
        40,
        45,
        50,
        55,
        60,
        float("inf")
    ],
    labels=[
        "18–25",
        "26–30",
        "31–35",
        "36–40",
        "41–45",
        "46–50",
        "51–55",
        "56–60",
        "61+"
    ],
    include_lowest=True
)


# =====================================================
# KPI CALCULATIONS
# =====================================================

average_age = (
    df["AGE"].mean()
)

youngest_customer = (
    df["AGE"].min()
)

oldest_customer = (
    df["AGE"].max()
)


# =====================================================
# HIGHEST RISK AGE GROUP
# =====================================================

age_group_risk = (
    df.groupby(
        "Age Group",
        observed=False
    )["TARGET"]
    .mean()
)

highest_risk_age_group = (
    age_group_risk.idxmax()
)


# =====================================================
# KPI CARDS
# =====================================================

st.header("📊 KPI Cards")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Average Age",
    f"{average_age:.2f}"
)

col2.metric(
    "Youngest Customer",
    f"{youngest_customer:.2f}"
)

col3.metric(
    "Oldest Customer",
    f"{oldest_customer:.2f}"
)

col4.metric(
    "Highest Risk Age Group",
    str(highest_risk_age_group)
)


# =====================================================
# AGE DISTRIBUTION HISTOGRAM
# =====================================================

st.header("📊 Age Distribution")

fig_age_distribution = px.histogram(
    df,
    x="AGE",
    title="Age Distribution Histogram",
    labels={
        "AGE": "Age"
    }
)

st.plotly_chart(
    fig_age_distribution,
    use_container_width=True
)


# =====================================================
# APPLICATIONS BY AGE GROUP
# =====================================================

st.header("📊 Applications by Age Group")

age_group_applications = (
    df["Age Group"]
    .value_counts()
    .sort_index()
    .reset_index()
)

age_group_applications.columns = [
    "Age Group",
    "Applications"
]

fig_age_group = px.bar(
    age_group_applications,
    x="Age Group",
    y="Applications",
    title="Applications by Age Group"
)

st.plotly_chart(
    fig_age_group,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY AGE
# =====================================================

st.header("📊 Default Rate by Age")

default_rate_by_age = (
    df.groupby("AGE")["TARGET"]
    .mean()
    .reset_index()
)

default_rate_by_age["Default Rate %"] = (
    default_rate_by_age["TARGET"] * 100
)

fig_default_age = px.line(
    default_rate_by_age,
    x="AGE",
    y="Default Rate %",
    title="Default Rate by Age",
    labels={
        "AGE": "Age"
    }
)

st.plotly_chart(
    fig_default_age,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY AGE GROUP
# =====================================================

st.header("📊 Default Rate by Age Group")

default_rate_age_group = (
    df.groupby(
        "Age Group",
        observed=False
    )["TARGET"]
    .mean()
    .reset_index()
)

default_rate_age_group["Default Rate %"] = (
    default_rate_age_group["TARGET"] * 100
)

fig_default_age_group = px.bar(
    default_rate_age_group,
    x="Age Group",
    y="Default Rate %",
    title="Default Rate by Age Group"
)

st.plotly_chart(
    fig_default_age_group,
    use_container_width=True
)


# =====================================================
# CREDIT AMOUNT BY AGE
# =====================================================

st.header("💰 Credit Amount by Age")

credit_by_age = (
    df.groupby("AGE")["AMT_CREDIT"]
    .mean()
    .reset_index()
)

fig_credit_age = px.line(
    credit_by_age,
    x="AGE",
    y="AMT_CREDIT",
    title="Credit Amount by Age",
    labels={
        "AGE": "Age",
        "AMT_CREDIT": "Average Credit Amount"
    }
)

st.plotly_chart(
    fig_credit_age,
    use_container_width=True
)


# =====================================================
# INCOME BY AGE
# =====================================================

st.header("💰 Income by Age")

income_by_age = (
    df.groupby("AGE")["AMT_INCOME_TOTAL"]
    .mean()
    .reset_index()
)

fig_income_age = px.line(
    income_by_age,
    x="AGE",
    y="AMT_INCOME_TOTAL",
    title="Income by Age",
    labels={
        "AGE": "Age",
        "AMT_INCOME_TOTAL": "Average Income"
    }
)

st.plotly_chart(
    fig_income_age,
    use_container_width=True
)