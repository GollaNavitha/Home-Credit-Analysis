import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Executive Overview",
    page_icon="📊",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("📊 Executive Overview")

st.write(
    "Overall picture of loan applicants and credit risk."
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

total_applications = len(df)

total_default_customers = (
    df["TARGET"] == 1
).sum()

total_non_default_customers = (
    df["TARGET"] == 0
).sum()

default_rate = (
    total_default_customers
    /
    total_applications
    * 100
)

total_credit_amount = (
    df["AMT_CREDIT"].sum()
)

average_credit_amount = (
    df["AMT_CREDIT"].mean()
)

average_income = (
    df["AMT_INCOME_TOTAL"].mean()
)

average_annuity = (
    df["AMT_ANNUITY"].mean()
)


# =====================================================
# KPI CARDS
# =====================================================

st.header("📊 KPI Cards")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Applications",
    f"{total_applications:,}"
)

col2.metric(
    "Total Default Customers",
    f"{total_default_customers:,}"
)

col3.metric(
    "Total Non-Default Customers",
    f"{total_non_default_customers:,}"
)

col4.metric(
    "Default Rate %",
    f"{default_rate:.2f}%"
)


col5, col6, col7, col8 = st.columns(4)

col5.metric(
    "Total Credit Amount",
    f"{total_credit_amount:,.2f}"
)

col6.metric(
    "Average Credit Amount",
    f"{average_credit_amount:,.2f}"
)

col7.metric(
    "Average Income",
    f"{average_income:,.2f}"
)

col8.metric(
    "Average Annuity",
    f"{average_annuity:,.2f}"
)


# =====================================================
# DEFAULT VS NON-DEFAULT CUSTOMERS
# =====================================================

st.header("📊 Default vs Non-Default Customers")

default_data = pd.DataFrame(
    {
        "Customer Type": [
            "Non-Default",
            "Default"
        ],
        "Count": [
            total_non_default_customers,
            total_default_customers
        ]
    }
)

fig_default = px.bar(
    default_data,
    x="Customer Type",
    y="Count",
    title="Default vs Non-Default Customers"
)

st.plotly_chart(
    fig_default,
    use_container_width=True
)


# =====================================================
# TOTAL APPLICATIONS BY GENDER
# =====================================================

st.header("👥 Total Applications by Gender")

gender_data = (
    df["CODE_GENDER"]
    .value_counts()
    .reset_index()
)

gender_data.columns = [
    "Gender",
    "Applications"
]

fig_gender = px.bar(
    gender_data,
    x="Gender",
    y="Applications",
    title="Total Applications by Gender"
)

st.plotly_chart(
    fig_gender,
    use_container_width=True
)


# =====================================================
# APPLICATIONS BY CONTRACT TYPE
# =====================================================

st.header("📄 Applications by Contract Type")

contract_data = (
    df["NAME_CONTRACT_TYPE"]
    .value_counts()
    .reset_index()
)

contract_data.columns = [
    "Contract Type",
    "Applications"
]

fig_contract = px.bar(
    contract_data,
    x="Contract Type",
    y="Applications",
    title="Applications by Contract Type"
)

st.plotly_chart(
    fig_contract,
    use_container_width=True
)


# =====================================================
# APPLICATIONS BY INCOME TYPE
# =====================================================

st.header("💼 Applications by Income Type")

income_type_data = (
    df["NAME_INCOME_TYPE"]
    .value_counts()
    .reset_index()
)

income_type_data.columns = [
    "Income Type",
    "Applications"
]

fig_income_type = px.bar(
    income_type_data,
    x="Income Type",
    y="Applications",
    title="Applications by Income Type"
)

st.plotly_chart(
    fig_income_type,
    use_container_width=True
)


# =====================================================
# CREDIT AMOUNT DISTRIBUTION
# =====================================================

st.header("💰 Credit Amount Distribution")

fig_credit = px.histogram(
    df,
    x="AMT_CREDIT",
    title="Credit Amount Distribution",
    labels={
        "AMT_CREDIT": "Credit Amount"
    }
)

st.plotly_chart(
    fig_credit,
    use_container_width=True
)


# =====================================================
# OVERALL APPLICANT SUMMARY
# =====================================================

st.header("📈 Overall Applicant Summary")

summary_data = pd.DataFrame(
    {
        "Category": [
            "Total Applications",
            "Default Customers",
            "Non-Default Customers"
        ],
        "Count": [
            total_applications,
            total_default_customers,
            total_non_default_customers
        ]
    }
)

fig_summary = px.bar(
    summary_data,
    x="Category",
    y="Count",
    title="Overall Applicant Summary"
)

st.plotly_chart(
    fig_summary,
    use_container_width=True
)


# =====================================================
# IMPORTANT INSIGHTS
# =====================================================

st.header("🔍 Important Insights")

most_common_income_type = (
    df["NAME_INCOME_TYPE"]
    .mode()[0]
)

most_common_education_level = (
    df["NAME_EDUCATION_TYPE"]
    .mode()[0]
)


# Highest Risk Customer Segment
risk_segment = (
    df.groupby("NAME_INCOME_TYPE")["TARGET"]
    .mean()
    .sort_values(
        ascending=False
    )
)

highest_risk_customer_segment = (
    risk_segment.index[0]
)

highest_risk_percentage = (
    risk_segment.iloc[0]
    * 100
)


st.write(
    f"**Overall Default Rate:** "
    f"{default_rate:.2f}%"
)

st.write(
    f"**Average Customer Income:** "
    f"{average_income:,.2f}"
)

st.write(
    f"**Average Loan Amount:** "
    f"{average_credit_amount:,.2f}"
)

st.write(
    f"**Most Common Income Type:** "
    f"{most_common_income_type}"
)

st.write(
    f"**Most Common Education Level:** "
    f"{most_common_education_level}"
)

st.write(
    f"**Highest Risk Customer Segment:** "
    f"{highest_risk_customer_segment} "
    f"({highest_risk_percentage:.2f}% default rate)"
)