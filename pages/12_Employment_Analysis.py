import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Employment Analysis",
    page_icon="💼",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("💼 Employment Analysis")

st.write(
    "Understand how employment status and work history affect credit risk."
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
# CLEAN DAYS_EMPLOYED
# =====================================================

df["DAYS_EMPLOYED_CLEAN"] = df["DAYS_EMPLOYED"].replace(
    365243,
    pd.NA
)


# =====================================================
# EMPLOYMENT YEARS
# =====================================================

df["Employment Years"] = (
    df["DAYS_EMPLOYED_CLEAN"].abs() / 365
)


# =====================================================
# KPI CALCULATIONS
# =====================================================

average_employment_years = df["Employment Years"].mean()

most_common_occupation = (
    df["OCCUPATION_TYPE"]
    .mode()[0]
)

most_common_income_type = (
    df["NAME_INCOME_TYPE"]
    .mode()[0]
)

occupation_default_rate = (
    df.groupby("OCCUPATION_TYPE")["TARGET"]
    .mean()
)

highest_risk_occupation = (
    occupation_default_rate.idxmax()
)


# =====================================================
# KPI CARDS
# =====================================================

st.header("📊 KPI Cards")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Average Employment Years",
    f"{average_employment_years:.2f}"
)

col2.metric(
    "Most Common Occupation",
    most_common_occupation
)

col3.metric(
    "Most Common Income Type",
    most_common_income_type
)

col4.metric(
    "Highest Risk Occupation",
    highest_risk_occupation
)


# =====================================================
# EMPLOYMENT YEARS DISTRIBUTION
# =====================================================

st.header("📊 Employment Years Distribution")

fig_employment = px.histogram(
    df,
    x="Employment Years",
    title="Employment Years Distribution"
)

st.plotly_chart(
    fig_employment,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY EMPLOYMENT YEARS
# =====================================================

st.header("📊 Default Rate by Employment Years")

df["Employment Years Group"] = pd.cut(
    df["Employment Years"],
    bins=10
)

employment_default_rate = (
    df.groupby(
        "Employment Years Group",
        observed=False
    )["TARGET"]
    .mean()
    .reset_index()
)

employment_default_rate["Default Rate %"] = (
    employment_default_rate["TARGET"] * 100
)

employment_default_rate["Employment Years Group"] = (
    employment_default_rate["Employment Years Group"]
    .astype(str)
)

fig_employment_default = px.bar(
    employment_default_rate,
    x="Employment Years Group",
    y="Default Rate %",
    title="Default Rate by Employment Years"
)

st.plotly_chart(
    fig_employment_default,
    use_container_width=True
)


# =====================================================
# APPLICATIONS BY INCOME TYPE
# =====================================================

st.header("📊 Applications by Income Type")

income_type_count = (
    df["NAME_INCOME_TYPE"]
    .value_counts()
    .reset_index()
)

income_type_count.columns = [
    "Income Type",
    "Applications"
]

fig_income_type = px.bar(
    income_type_count,
    x="Income Type",
    y="Applications",
    title="Applications by Income Type"
)

st.plotly_chart(
    fig_income_type,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY INCOME TYPE
# =====================================================

st.header("📊 Default Rate by Income Type")

income_default_rate = (
    df.groupby("NAME_INCOME_TYPE")["TARGET"]
    .mean()
    .reset_index()
)

income_default_rate["Default Rate %"] = (
    income_default_rate["TARGET"] * 100
)

fig_income_default = px.bar(
    income_default_rate,
    x="NAME_INCOME_TYPE",
    y="Default Rate %",
    title="Default Rate by Income Type"
)

st.plotly_chart(
    fig_income_default,
    use_container_width=True
)


# =====================================================
# APPLICATIONS BY OCCUPATION
# =====================================================

st.header("📊 Applications by Occupation")

occupation_count = (
    df["OCCUPATION_TYPE"]
    .value_counts()
    .reset_index()
)

occupation_count.columns = [
    "Occupation",
    "Applications"
]

fig_occupation = px.bar(
    occupation_count,
    x="Occupation",
    y="Applications",
    title="Applications by Occupation"
)

st.plotly_chart(
    fig_occupation,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY OCCUPATION
# =====================================================

st.header("📊 Default Rate by Occupation")

occupation_default = (
    df.groupby("OCCUPATION_TYPE")["TARGET"]
    .mean()
    .reset_index()
)

occupation_default["Default Rate %"] = (
    occupation_default["TARGET"] * 100
)

fig_occupation_default = px.bar(
    occupation_default,
    x="OCCUPATION_TYPE",
    y="Default Rate %",
    title="Default Rate by Occupation"
)

st.plotly_chart(
    fig_occupation_default,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY ORGANIZATION TYPE
# =====================================================

st.header("📊 Default Rate by Organization Type")

organization_default = (
    df.groupby("ORGANIZATION_TYPE")["TARGET"]
    .mean()
    .reset_index()
)

organization_default["Default Rate %"] = (
    organization_default["TARGET"] * 100
)

fig_organization = px.bar(
    organization_default,
    x="ORGANIZATION_TYPE",
    y="Default Rate %",
    title="Default Rate by Organization Type"
)

st.plotly_chart(
    fig_organization,
    use_container_width=True
)