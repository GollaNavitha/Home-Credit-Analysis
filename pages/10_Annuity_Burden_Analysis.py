import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Annuity Burden Analysis",
    page_icon="💵",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("💵 Annuity Burden Analysis")

st.write(
    "Understand the repayment burden relative to customer income."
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
# ANNUITY-INCOME RATIO
# =====================================================

df["Annuity Income Ratio"] = (
    df["AMT_ANNUITY"]
    /
    df["AMT_INCOME_TOTAL"]
)


# =====================================================
# RISK GROUPS
# =====================================================

df["Repayment Burden Group"] = pd.qcut(
    df["Annuity Income Ratio"],
    q=4,
    labels=[
        "Low Repayment Burden",
        "Medium Repayment Burden",
        "High Repayment Burden",
        "Very High Repayment Burden"
    ],
    duplicates="drop"
)


# =====================================================
# ANNUITY-TO-INCOME DISTRIBUTION
# =====================================================

st.header("📊 Annuity-to-Income Distribution")

fig_distribution = px.histogram(
    df,
    x="Annuity Income Ratio",
    title="Annuity-to-Income Distribution"
)

st.plotly_chart(
    fig_distribution,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY RATIO
# =====================================================

st.header("📊 Default Rate by Ratio")

default_rate_ratio = (
    df.groupby(
        "Repayment Burden Group",
        observed=False
    )["TARGET"]
    .mean()
    .reset_index()
)

default_rate_ratio["Default Rate %"] = (
    default_rate_ratio["TARGET"] * 100
)

fig_default_ratio = px.bar(
    default_rate_ratio,
    x="Repayment Burden Group",
    y="Default Rate %",
    title="Default Rate by Ratio"
)

st.plotly_chart(
    fig_default_ratio,
    use_container_width=True
)


# =====================================================
# RATIO BY GENDER
# =====================================================

st.header("📊 Ratio by Gender")

ratio_gender = (
    df.groupby("CODE_GENDER")[
        "Annuity Income Ratio"
    ]
    .mean()
    .reset_index()
)

fig_gender = px.bar(
    ratio_gender,
    x="CODE_GENDER",
    y="Annuity Income Ratio",
    title="Ratio by Gender",
    labels={
        "CODE_GENDER": "Gender"
    }
)

st.plotly_chart(
    fig_gender,
    use_container_width=True
)


# =====================================================
# RATIO BY INCOME TYPE
# =====================================================

st.header("📊 Ratio by Income Type")

ratio_income_type = (
    df.groupby("NAME_INCOME_TYPE")[
        "Annuity Income Ratio"
    ]
    .mean()
    .reset_index()
)

fig_income_type = px.bar(
    ratio_income_type,
    x="NAME_INCOME_TYPE",
    y="Annuity Income Ratio",
    title="Ratio by Income Type",
    labels={
        "NAME_INCOME_TYPE": "Income Type"
    }
)

st.plotly_chart(
    fig_income_type,
    use_container_width=True
)


# =====================================================
# RATIO BY EDUCATION
# =====================================================

st.header("📊 Ratio by Education")

ratio_education = (
    df.groupby("NAME_EDUCATION_TYPE")[
        "Annuity Income Ratio"
    ]
    .mean()
    .reset_index()
)

fig_education = px.bar(
    ratio_education,
    x="NAME_EDUCATION_TYPE",
    y="Annuity Income Ratio",
    title="Ratio by Education",
    labels={
        "NAME_EDUCATION_TYPE": "Education"
    }
)

st.plotly_chart(
    fig_education,
    use_container_width=True
)


# =====================================================
# RATIO VS TARGET
# =====================================================

st.header("📊 Ratio vs TARGET")

fig_ratio_target = px.box(
    df,
    x="TARGET",
    y="Annuity Income Ratio",
    title="Ratio vs TARGET",
    labels={
        "TARGET": "TARGET"
    }
)

st.plotly_chart(
    fig_ratio_target,
    use_container_width=True
)