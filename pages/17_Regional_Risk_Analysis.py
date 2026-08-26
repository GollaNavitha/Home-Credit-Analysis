import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Regional Risk Analysis",
    page_icon="🌍",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("🌍 Regional Risk Analysis")

st.write(
    "Analyze whether customer location characteristics affect default risk."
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

most_common_region_rating = (
    df["REGION_RATING_CLIENT"]
    .mode()[0]
)

region_rating_default = (
    df
    .groupby("REGION_RATING_CLIENT")["TARGET"]
    .mean()
)

highest_risk_region_rating = (
    region_rating_default.idxmax()
)

average_regional_population = (
    df["REGION_POPULATION_RELATIVE"]
    .mean()
)


# =====================================================
# KPI CARDS
# =====================================================

st.header("📊 KPI Cards")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Most Common Region Rating",
    most_common_region_rating
)

col2.metric(
    "Highest Risk Region Rating",
    highest_risk_region_rating
)

col3.metric(
    "Average Regional Population Indicator",
    f"{average_regional_population:.6f}"
)


# =====================================================
# CUSTOMERS BY REGION RATING
# =====================================================

st.header("📊 Customers by Region Rating")

region_count = (
    df["REGION_RATING_CLIENT"]
    .value_counts()
    .sort_index()
    .reset_index()
)

region_count.columns = [
    "Region Rating",
    "Customers"
]

fig_region_count = px.bar(
    region_count,
    x="Region Rating",
    y="Customers",
    title="Customers by Region Rating"
)

st.plotly_chart(
    fig_region_count,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY REGION RATING
# =====================================================

st.header("📊 Default Rate by Region Rating")

region_default = (
    df
    .groupby("REGION_RATING_CLIENT")["TARGET"]
    .mean()
    .reset_index()
)

region_default["Default Rate %"] = (
    region_default["TARGET"] * 100
)

fig_region_default = px.bar(
    region_default,
    x="REGION_RATING_CLIENT",
    y="Default Rate %",
    title="Default Rate by Region Rating",
    labels={
        "REGION_RATING_CLIENT": "Region Rating"
    }
)

st.plotly_chart(
    fig_region_default,
    use_container_width=True
)


# =====================================================
# CREDIT BY REGION RATING
# =====================================================

st.header("📊 Credit by Region Rating")

region_credit = (
    df
    .groupby("REGION_RATING_CLIENT")["AMT_CREDIT"]
    .mean()
    .reset_index()
)

fig_region_credit = px.bar(
    region_credit,
    x="REGION_RATING_CLIENT",
    y="AMT_CREDIT",
    title="Credit by Region Rating",
    labels={
        "REGION_RATING_CLIENT": "Region Rating",
        "AMT_CREDIT": "Average Credit"
    }
)

st.plotly_chart(
    fig_region_credit,
    use_container_width=True
)


# =====================================================
# INCOME BY REGION RATING
# =====================================================

st.header("📊 Income by Region Rating")

region_income = (
    df
    .groupby("REGION_RATING_CLIENT")["AMT_INCOME_TOTAL"]
    .mean()
    .reset_index()
)

fig_region_income = px.bar(
    region_income,
    x="REGION_RATING_CLIENT",
    y="AMT_INCOME_TOTAL",
    title="Income by Region Rating",
    labels={
        "REGION_RATING_CLIENT": "Region Rating",
        "AMT_INCOME_TOTAL": "Average Income"
    }
)

st.plotly_chart(
    fig_region_income,
    use_container_width=True
)


# =====================================================
# REGION MISMATCH VS DEFAULT
# =====================================================

st.header("📊 Region Mismatch vs Default")

df["Region Mismatch"] = (
    (
        df["REG_REGION_NOT_LIVE_REGION"] == 1
    )
    |
    (
        df["REG_REGION_NOT_WORK_REGION"] == 1
    )
)

df["Region Mismatch"] = (
    df["Region Mismatch"]
    .map({
        True: "Mismatch",
        False: "No Mismatch"
    })
)

region_mismatch_default = (
    df
    .groupby("Region Mismatch")["TARGET"]
    .mean()
    .reset_index()
)

region_mismatch_default["Default Rate %"] = (
    region_mismatch_default["TARGET"] * 100
)

fig_region_mismatch = px.bar(
    region_mismatch_default,
    x="Region Mismatch",
    y="Default Rate %",
    title="Region Mismatch vs Default"
)

st.plotly_chart(
    fig_region_mismatch,
    use_container_width=True
)


# =====================================================
# CITY MISMATCH VS DEFAULT
# =====================================================

st.header("📊 City Mismatch vs Default")

df["City Mismatch"] = (
    (
        df["REG_CITY_NOT_LIVE_CITY"] == 1
    )
    |
    (
        df["REG_CITY_NOT_WORK_CITY"] == 1
    )
)

df["City Mismatch"] = (
    df["City Mismatch"]
    .map({
        True: "Mismatch",
        False: "No Mismatch"
    })
)

city_mismatch_default = (
    df
    .groupby("City Mismatch")["TARGET"]
    .mean()
    .reset_index()
)

city_mismatch_default["Default Rate %"] = (
    city_mismatch_default["TARGET"] * 100
)

fig_city_mismatch = px.bar(
    city_mismatch_default,
    x="City Mismatch",
    y="Default Rate %",
    title="City Mismatch vs Default"
)

st.plotly_chart(
    fig_city_mismatch,
    use_container_width=True
)