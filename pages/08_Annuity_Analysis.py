import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Annuity Analysis",
    page_icon="💰",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("💰 Annuity Analysis")

st.write(
    "Study customers' annual loan payment obligations."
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

average_annuity = df["AMT_ANNUITY"].mean()

median_annuity = df["AMT_ANNUITY"].median()

maximum_annuity = df["AMT_ANNUITY"].max()

average_annuity_defaulters = (
    df.loc[
        df["TARGET"] == 1,
        "AMT_ANNUITY"
    ]
    .mean()
)


# =====================================================
# KPI CARDS
# =====================================================

st.header("📊 KPI Cards")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Average Annuity",
    f"{average_annuity:,.2f}"
)

col2.metric(
    "Median Annuity",
    f"{median_annuity:,.2f}"
)

col3.metric(
    "Maximum Annuity",
    f"{maximum_annuity:,.2f}"
)

col4.metric(
    "Average Annuity for Defaulters",
    f"{average_annuity_defaulters:,.2f}"
)


# =====================================================
# ANNUITY GROUPS
# =====================================================

df["Annuity Group"] = pd.qcut(
    df["AMT_ANNUITY"],
    q=5,
    duplicates="drop"
)


# =====================================================
# ANNUITY DISTRIBUTION
# =====================================================

st.header("📊 Annuity Distribution")

fig_annuity_distribution = px.histogram(
    df,
    x="AMT_ANNUITY",
    title="Annuity Distribution",
    labels={
        "AMT_ANNUITY": "Annuity Amount"
    }
)

st.plotly_chart(
    fig_annuity_distribution,
    use_container_width=True
)


# =====================================================
# ANNUITY BY TARGET
# =====================================================

st.header("📊 Annuity by TARGET")

fig_annuity_target = px.box(
    df,
    x="TARGET",
    y="AMT_ANNUITY",
    title="Annuity by TARGET",
    labels={
        "TARGET": "TARGET",
        "AMT_ANNUITY": "Annuity Amount"
    }
)

st.plotly_chart(
    fig_annuity_target,
    use_container_width=True
)


# =====================================================
# ANNUITY VS INCOME
# =====================================================

st.header("📊 Annuity vs Income")

fig_annuity_income = px.scatter(
    df,
    x="AMT_INCOME_TOTAL",
    y="AMT_ANNUITY",
    title="Annuity vs Income",
    labels={
        "AMT_INCOME_TOTAL": "Income",
        "AMT_ANNUITY": "Annuity"
    }
)

st.plotly_chart(
    fig_annuity_income,
    use_container_width=True
)


# =====================================================
# ANNUITY VS CREDIT
# =====================================================

st.header("📊 Annuity vs Credit")

fig_annuity_credit = px.scatter(
    df,
    x="AMT_CREDIT",
    y="AMT_ANNUITY",
    title="Annuity vs Credit",
    labels={
        "AMT_CREDIT": "Credit Amount",
        "AMT_ANNUITY": "Annuity"
    }
)

st.plotly_chart(
    fig_annuity_credit,
    use_container_width=True
)


# =====================================================
# AVERAGE ANNUITY BY INCOME TYPE
# =====================================================

st.header("📊 Average Annuity by Income Type")

annuity_income_type = (
    df.groupby("NAME_INCOME_TYPE")["AMT_ANNUITY"]
    .mean()
    .reset_index()
)

fig_annuity_income_type = px.bar(
    annuity_income_type,
    x="NAME_INCOME_TYPE",
    y="AMT_ANNUITY",
    title="Average Annuity by Income Type",
    labels={
        "NAME_INCOME_TYPE": "Income Type",
        "AMT_ANNUITY": "Average Annuity"
    }
)

st.plotly_chart(
    fig_annuity_income_type,
    use_container_width=True
)


# =====================================================
# DEFAULT RATE BY ANNUITY GROUP
# =====================================================

st.header("📊 Default Rate by Annuity Group")

annuity_default_rate = (
    df.groupby(
        "Annuity Group",
        observed=False
    )["TARGET"]
    .mean()
    .reset_index()
)

annuity_default_rate["Default Rate %"] = (
    annuity_default_rate["TARGET"] * 100
)

annuity_default_rate["Annuity Group"] = (
    annuity_default_rate["Annuity Group"]
    .astype(str)
)

fig_default_annuity = px.bar(
    annuity_default_rate,
    x="Annuity Group",
    y="Default Rate %",
    title="Default Rate by Annuity Group",
    labels={
        "Annuity Group": "Annuity Group",
        "Default Rate %": "Default Rate %"
    }
)

st.plotly_chart(
    fig_default_annuity,
    use_container_width=True
)