import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Customer Demographic Analysis",
    page_icon="👥",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("👥 Customer Demographic Analysis")

st.write(
    "Understand demographic characteristics of Home Credit applicants."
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
# =====================================================

df["AGE"] = (
    -df["DAYS_BIRTH"] / 365
).round(0)


# =====================================================
# FILTERS
# =====================================================

st.sidebar.header("Filters")


# Gender Filter
gender_options = df["CODE_GENDER"].dropna().unique()

selected_gender = st.sidebar.multiselect(
    "Gender",
    options=gender_options,
    default=gender_options
)


# Age Filter
min_age = int(df["AGE"].min())
max_age = int(df["AGE"].max())

selected_age = st.sidebar.slider(
    "Age",
    min_value=min_age,
    max_value=max_age,
    value=(min_age, max_age)
)


# Family Status Filter
family_status_options = (
    df["NAME_FAMILY_STATUS"]
    .dropna()
    .unique()
)

selected_family_status = st.sidebar.multiselect(
    "Family Status",
    options=family_status_options,
    default=family_status_options
)


# Education Filter
education_options = (
    df["NAME_EDUCATION_TYPE"]
    .dropna()
    .unique()
)

selected_education = st.sidebar.multiselect(
    "Education",
    options=education_options,
    default=education_options
)


# Housing Type Filter
housing_options = (
    df["NAME_HOUSING_TYPE"]
    .dropna()
    .unique()
)

selected_housing = st.sidebar.multiselect(
    "Housing Type",
    options=housing_options,
    default=housing_options
)


# =====================================================
# APPLY FILTERS
# =====================================================

filtered_df = df[
    (df["CODE_GENDER"].isin(selected_gender))
    &
    (df["AGE"] >= selected_age[0])
    &
    (df["AGE"] <= selected_age[1])
    &
    (
        df["NAME_FAMILY_STATUS"]
        .isin(selected_family_status)
    )
    &
    (
        df["NAME_EDUCATION_TYPE"]
        .isin(selected_education)
    )
    &
    (
        df["NAME_HOUSING_TYPE"]
        .isin(selected_housing)
    )
]


# =====================================================
# KPI CALCULATIONS
# =====================================================

total_customers = len(filtered_df)

average_age = (
    filtered_df["AGE"].mean()
)

male_customers = (
    filtered_df["CODE_GENDER"] == "M"
).sum()

female_customers = (
    filtered_df["CODE_GENDER"] == "F"
).sum()

average_family_size = (
    filtered_df["CNT_FAM_MEMBERS"].mean()
)


# =====================================================
# KPI CARDS
# =====================================================

st.header("📊 KPI Cards")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Total Customers",
    f"{total_customers:,}"
)

col2.metric(
    "Average Age",
    f"{average_age:.2f}"
)

col3.metric(
    "Male Customers",
    f"{male_customers:,}"
)

col4.metric(
    "Female Customers",
    f"{female_customers:,}"
)

col5.metric(
    "Average Family Size",
    f"{average_family_size:.2f}"
)


# =====================================================
# CUSTOMERS BY GENDER
# =====================================================

st.header("👥 Customers by Gender")

gender_data = (
    filtered_df["CODE_GENDER"]
    .value_counts()
    .reset_index()
)

gender_data.columns = [
    "Gender",
    "Customers"
]

fig_gender = px.bar(
    gender_data,
    x="Gender",
    y="Customers",
    title="Customers by Gender"
)

st.plotly_chart(
    fig_gender,
    use_container_width=True
)


# =====================================================
# CREATE AGE GROUPS
# =====================================================

filtered_df = filtered_df.copy()

filtered_df["Age Group"] = pd.cut(
    filtered_df["AGE"],
    bins=[0, 20, 30, 40, 50, 60, 100],
    labels=[
        "0-20",
        "21-30",
        "31-40",
        "41-50",
        "51-60",
        "60+"
    ]
)


# =====================================================
# CUSTOMERS BY AGE GROUP
# =====================================================

st.header("🎂 Customers by Age Group")

age_group_data = (
    filtered_df["Age Group"]
    .value_counts()
    .sort_index()
    .reset_index()
)

age_group_data.columns = [
    "Age Group",
    "Customers"
]

fig_age = px.bar(
    age_group_data,
    x="Age Group",
    y="Customers",
    title="Customers by Age Group"
)

st.plotly_chart(
    fig_age,
    use_container_width=True
)


# =====================================================
# CUSTOMERS BY FAMILY STATUS
# =====================================================

st.header("👨‍👩‍👧 Customers by Family Status")

family_data = (
    filtered_df["NAME_FAMILY_STATUS"]
    .value_counts()
    .reset_index()
)

family_data.columns = [
    "Family Status",
    "Customers"
]

fig_family = px.bar(
    family_data,
    x="Family Status",
    y="Customers",
    title="Customers by Family Status"
)

st.plotly_chart(
    fig_family,
    use_container_width=True
)


# =====================================================
# CUSTOMERS BY EDUCATION
# =====================================================

st.header("🎓 Customers by Education")

education_data = (
    filtered_df["NAME_EDUCATION_TYPE"]
    .value_counts()
    .reset_index()
)

education_data.columns = [
    "Education",
    "Customers"
]

fig_education = px.bar(
    education_data,
    x="Education",
    y="Customers",
    title="Customers by Education"
)

st.plotly_chart(
    fig_education,
    use_container_width=True
)


# =====================================================
# CUSTOMERS BY HOUSING TYPE
# =====================================================

st.header("🏠 Customers by Housing Type")

housing_data = (
    filtered_df["NAME_HOUSING_TYPE"]
    .value_counts()
    .reset_index()
)

housing_data.columns = [
    "Housing Type",
    "Customers"
]

fig_housing = px.bar(
    housing_data,
    x="Housing Type",
    y="Customers",
    title="Customers by Housing Type"
)

st.plotly_chart(
    fig_housing,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY DEMOGRAPHIC GROUP
# =====================================================

st.header("📊 Default Rate by Demographic Group")


demographic_group = st.selectbox(
    "Select Demographic Group",
    [
        "Gender",
        "Age Group",
        "Family Status",
        "Education",
        "Housing Type"
    ]
)


if demographic_group == "Gender":

    default_rate_data = (
        filtered_df
        .groupby("CODE_GENDER")["TARGET"]
        .mean()
        .reset_index()
    )

    default_rate_data["Default Rate %"] = (
        default_rate_data["TARGET"] * 100
    )

    fig_default = px.bar(
        default_rate_data,
        x="CODE_GENDER",
        y="Default Rate %",
        title="Default Rate by Gender"
    )


elif demographic_group == "Age Group":

    default_rate_data = (
        filtered_df
        .groupby(
            "Age Group",
            observed=False
        )["TARGET"]
        .mean()
        .reset_index()
    )

    default_rate_data["Default Rate %"] = (
        default_rate_data["TARGET"] * 100
    )

    fig_default = px.bar(
        default_rate_data,
        x="Age Group",
        y="Default Rate %",
        title="Default Rate by Age Group"
    )


elif demographic_group == "Family Status":

    default_rate_data = (
        filtered_df
        .groupby("NAME_FAMILY_STATUS")["TARGET"]
        .mean()
        .reset_index()
    )

    default_rate_data["Default Rate %"] = (
        default_rate_data["TARGET"] * 100
    )

    fig_default = px.bar(
        default_rate_data,
        x="NAME_FAMILY_STATUS",
        y="Default Rate %",
        title="Default Rate by Family Status"
    )


elif demographic_group == "Education":

    default_rate_data = (
        filtered_df
        .groupby("NAME_EDUCATION_TYPE")["TARGET"]
        .mean()
        .reset_index()
    )

    default_rate_data["Default Rate %"] = (
        default_rate_data["TARGET"] * 100
    )

    fig_default = px.bar(
        default_rate_data,
        x="NAME_EDUCATION_TYPE",
        y="Default Rate %",
        title="Default Rate by Education"
    )


else:

    default_rate_data = (
        filtered_df
        .groupby("NAME_HOUSING_TYPE")["TARGET"]
        .mean()
        .reset_index()
    )

    default_rate_data["Default Rate %"] = (
        default_rate_data["TARGET"] * 100
    )

    fig_default = px.bar(
        default_rate_data,
        x="NAME_HOUSING_TYPE",
        y="Default Rate %",
        title="Default Rate by Housing Type"
    )


st.plotly_chart(
    fig_default,
    use_container_width=True
)