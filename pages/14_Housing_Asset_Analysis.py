import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Housing & Asset Analysis",
    page_icon="🏠",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("🏠 Housing & Asset Analysis")

st.write(
    "Analyze property and vehicle ownership."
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

car_owners = (
    df["FLAG_OWN_CAR"] == "Y"
).sum()

property_owners = (
    df["FLAG_OWN_REALTY"] == "Y"
).sum()

customers_owning_both = (
    (
        df["FLAG_OWN_CAR"] == "Y"
    )
    &
    (
        df["FLAG_OWN_REALTY"] == "Y"
    )
).sum()

property_owner_data = df[
    df["FLAG_OWN_REALTY"] == "Y"
]

default_rate_property_owners = (
    property_owner_data["TARGET"].mean() * 100
)


# =====================================================
# KPI CARDS
# =====================================================

st.header("📊 KPI Cards")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Car Owners",
    f"{car_owners:,}"
)

col2.metric(
    "Property Owners",
    f"{property_owners:,}"
)

col3.metric(
    "Customers Owning Both",
    f"{customers_owning_both:,}"
)

col4.metric(
    "Default Rate of Property Owners",
    f"{default_rate_property_owners:.2f}%"
)


# =====================================================
# CAR OWNERSHIP DISTRIBUTION
# =====================================================

st.header("📊 Car Ownership Distribution")

car_count = (
    df["FLAG_OWN_CAR"]
    .value_counts()
    .reset_index()
)

car_count.columns = [
    "Car Ownership",
    "Customers"
]

fig_car = px.bar(
    car_count,
    x="Car Ownership",
    y="Customers",
    title="Car Ownership Distribution"
)

st.plotly_chart(
    fig_car,
    use_container_width=True
)


# =====================================================
# PROPERTY OWNERSHIP DISTRIBUTION
# =====================================================

st.header("📊 Property Ownership Distribution")

property_count = (
    df["FLAG_OWN_REALTY"]
    .value_counts()
    .reset_index()
)

property_count.columns = [
    "Property Ownership",
    "Customers"
]

fig_property = px.bar(
    property_count,
    x="Property Ownership",
    y="Customers",
    title="Property Ownership Distribution"
)

st.plotly_chart(
    fig_property,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY CAR OWNERSHIP
# =====================================================

st.header("📊 Default Rate by Car Ownership")

car_default = (
    df.groupby("FLAG_OWN_CAR")["TARGET"]
    .mean()
    .reset_index()
)

car_default["Default Rate %"] = (
    car_default["TARGET"] * 100
)

fig_car_default = px.bar(
    car_default,
    x="FLAG_OWN_CAR",
    y="Default Rate %",
    title="Default Rate by Car Ownership"
)

st.plotly_chart(
    fig_car_default,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY PROPERTY OWNERSHIP
# =====================================================

st.header("📊 Default Rate by Property Ownership")

property_default = (
    df.groupby("FLAG_OWN_REALTY")["TARGET"]
    .mean()
    .reset_index()
)

property_default["Default Rate %"] = (
    property_default["TARGET"] * 100
)

fig_property_default = px.bar(
    property_default,
    x="FLAG_OWN_REALTY",
    y="Default Rate %",
    title="Default Rate by Property Ownership"
)

st.plotly_chart(
    fig_property_default,
    use_container_width=True
)


# =====================================================
# APPLICANTS BY HOUSING TYPE
# =====================================================

st.header("📊 Applicants by Housing Type")

housing_count = (
    df["NAME_HOUSING_TYPE"]
    .value_counts()
    .reset_index()
)

housing_count.columns = [
    "Housing Type",
    "Applicants"
]

fig_housing = px.bar(
    housing_count,
    x="Housing Type",
    y="Applicants",
    title="Applicants by Housing Type"
)

st.plotly_chart(
    fig_housing,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY HOUSING TYPE
# =====================================================

st.header("📊 Default Rate by Housing Type")

housing_default = (
    df.groupby("NAME_HOUSING_TYPE")["TARGET"]
    .mean()
    .reset_index()
)

housing_default["Default Rate %"] = (
    housing_default["TARGET"] * 100
)

fig_housing_default = px.bar(
    housing_default,
    x="NAME_HOUSING_TYPE",
    y="Default Rate %",
    title="Default Rate by Housing Type"
)

st.plotly_chart(
    fig_housing_default,
    use_container_width=True
)


# =====================================================
# AVERAGE CREDIT BY HOUSING TYPE
# =====================================================

st.header("📊 Average Credit by Housing Type")

housing_credit = (
    df.groupby("NAME_HOUSING_TYPE")["AMT_CREDIT"]
    .mean()
    .reset_index()
)

fig_housing_credit = px.bar(
    housing_credit,
    x="NAME_HOUSING_TYPE",
    y="AMT_CREDIT",
    title="Average Credit by Housing Type",
    labels={
        "NAME_HOUSING_TYPE": "Housing Type",
        "AMT_CREDIT": "Average Credit"
    }
)

st.plotly_chart(
    fig_housing_credit,
    use_container_width=True
)