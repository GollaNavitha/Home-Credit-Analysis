import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Family & Children Analysis",
    page_icon="👨‍👩‍👧",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("👨‍👩‍👧 Family & Children Analysis")

st.write(
    "Study whether household characteristics influence credit risk."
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
# KPI CALCULATIONS
# =====================================================

average_children = df["CNT_CHILDREN"].mean()

average_family_members = df["CNT_FAM_MEMBERS"].mean()

customers_with_children = (
    df["CNT_CHILDREN"] > 0
).sum()

customers_without_children = (
    df["CNT_CHILDREN"] == 0
).sum()

family_default_rate = (
    df.groupby("NAME_FAMILY_STATUS")["TARGET"]
    .mean()
)

highest_risk_family_type = (
    family_default_rate.idxmax()
)


# =====================================================
# KPI CARDS
# =====================================================

st.header("📊 KPI Cards")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Average Children",
    f"{average_children:.2f}"
)

col2.metric(
    "Average Family Members",
    f"{average_family_members:.2f}"
)

col3.metric(
    "Customers with Children",
    f"{customers_with_children:,}"
)

col4.metric(
    "Customers without Children",
    f"{customers_without_children:,}"
)

col5.metric(
    "Highest Risk Family Type",
    highest_risk_family_type
)


# =====================================================
# CUSTOMERS BY NUMBER OF CHILDREN
# =====================================================

st.header("📊 Customers by Number of Children")

children_count = (
    df["CNT_CHILDREN"]
    .value_counts()
    .sort_index()
    .reset_index()
)

children_count.columns = [
    "Number of Children",
    "Customers"
]

fig_children = px.bar(
    children_count,
    x="Number of Children",
    y="Customers",
    title="Customers by Number of Children"
)

st.plotly_chart(
    fig_children,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY NUMBER OF CHILDREN
# =====================================================

st.header("📊 Default Rate by Number of Children")

children_default = (
    df.groupby("CNT_CHILDREN")["TARGET"]
    .mean()
    .reset_index()
)

children_default["Default Rate %"] = (
    children_default["TARGET"] * 100
)

fig_children_default = px.bar(
    children_default,
    x="CNT_CHILDREN",
    y="Default Rate %",
    title="Default Rate by Number of Children",
    labels={
        "CNT_CHILDREN": "Number of Children"
    }
)

st.plotly_chart(
    fig_children_default,
    use_container_width=True
)


# =====================================================
# CUSTOMERS BY FAMILY SIZE
# =====================================================

st.header("📊 Customers by Family Size")

family_size_count = (
    df["CNT_FAM_MEMBERS"]
    .value_counts()
    .sort_index()
    .reset_index()
)

family_size_count.columns = [
    "Family Size",
    "Customers"
]

fig_family_size = px.bar(
    family_size_count,
    x="Family Size",
    y="Customers",
    title="Customers by Family Size"
)

st.plotly_chart(
    fig_family_size,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY FAMILY SIZE
# =====================================================

st.header("📊 Default Rate by Family Size")

family_size_default = (
    df.groupby("CNT_FAM_MEMBERS")["TARGET"]
    .mean()
    .reset_index()
)

family_size_default["Default Rate %"] = (
    family_size_default["TARGET"] * 100
)

fig_family_default = px.bar(
    family_size_default,
    x="CNT_FAM_MEMBERS",
    y="Default Rate %",
    title="Default Rate by Family Size",
    labels={
        "CNT_FAM_MEMBERS": "Family Size"
    }
)

st.plotly_chart(
    fig_family_default,
    use_container_width=True
)


# =====================================================
# APPLICATIONS BY FAMILY STATUS
# =====================================================

st.header("📊 Applications by Family Status")

family_status_count = (
    df["NAME_FAMILY_STATUS"]
    .value_counts()
    .reset_index()
)

family_status_count.columns = [
    "Family Status",
    "Applications"
]

fig_family_status = px.bar(
    family_status_count,
    x="Family Status",
    y="Applications",
    title="Applications by Family Status"
)

st.plotly_chart(
    fig_family_status,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY FAMILY STATUS
# =====================================================

st.header("📊 Default Rate by Family Status")

family_status_default = (
    df.groupby("NAME_FAMILY_STATUS")["TARGET"]
    .mean()
    .reset_index()
)

family_status_default["Default Rate %"] = (
    family_status_default["TARGET"] * 100
)

fig_family_status_default = px.bar(
    family_status_default,
    x="NAME_FAMILY_STATUS",
    y="Default Rate %",
    title="Default Rate by Family Status"
)

st.plotly_chart(
    fig_family_status_default,
    use_container_width=True
)


# =====================================================
# INCOME VS FAMILY SIZE
# =====================================================

st.header("📊 Income vs Family Size")

fig_income_family = px.scatter(
    df,
    x="CNT_FAM_MEMBERS",
    y="AMT_INCOME_TOTAL",
    title="Income vs Family Size",
    labels={
        "CNT_FAM_MEMBERS": "Family Size",
        "AMT_INCOME_TOTAL": "Income"
    }
)

st.plotly_chart(
    fig_income_family,
    use_container_width=True
)