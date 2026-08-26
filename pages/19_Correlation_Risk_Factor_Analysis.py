import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Correlation & Risk Factor Analysis",
    page_icon="📈",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("📈 Correlation & Risk Factor Analysis")

st.write(
    "Identify important numerical relationships associated with loan default."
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
# DERIVED FEATURES
# =====================================================

df["Credit to Income Ratio"] = (
    df["AMT_CREDIT"]
    /
    df["AMT_INCOME_TOTAL"]
)

df["Annuity to Income Ratio"] = (
    df["AMT_ANNUITY"]
    /
    df["AMT_INCOME_TOTAL"]
)

df["Age"] = (
    df["DAYS_BIRTH"].abs() / 365
)

df["Employment Years"] = (
    df["DAYS_EMPLOYED"]
    .replace(365243, pd.NA)
    .abs()
    / 365
)


# =====================================================
# NUMERICAL FEATURES
# =====================================================

numerical_columns = [
    "TARGET",
    "AMT_INCOME_TOTAL",
    "AMT_CREDIT",
    "AMT_ANNUITY",
    "AMT_GOODS_PRICE",
    "DAYS_BIRTH",
    "DAYS_EMPLOYED",
    "EXT_SOURCE_1",
    "EXT_SOURCE_2",
    "EXT_SOURCE_3",
    "CNT_CHILDREN",
    "CNT_FAM_MEMBERS"
]

correlation_data = df[
    numerical_columns
]


# =====================================================
# CORRELATION MATRIX
# =====================================================

correlation_matrix = (
    correlation_data
    .corr()
)


# =====================================================
# CORRELATION HEATMAP
# =====================================================

st.header("📊 Correlation Heatmap")

fig_heatmap = px.imshow(
    correlation_matrix,
    text_auto=".2f",
    title="Correlation Heatmap",
    aspect="auto"
)

st.plotly_chart(
    fig_heatmap,
    use_container_width=True
)


# =====================================================
# CORRELATION WITH TARGET
# =====================================================

st.header("📊 Correlation with TARGET")

target_correlation = (
    correlation_matrix["TARGET"]
    .drop("TARGET")
    .sort_values()
    .reset_index()
)

target_correlation.columns = [
    "Feature",
    "Correlation"
]

fig_target_correlation = px.bar(
    target_correlation,
    x="Feature",
    y="Correlation",
    title="Correlation with TARGET"
)

st.plotly_chart(
    fig_target_correlation,
    use_container_width=True
)


# =====================================================
# TOP POSITIVE CORRELATIONS
# =====================================================

st.header("📊 Top Positive Correlations")

positive_correlations = (
    target_correlation[
        target_correlation["Correlation"] > 0
    ]
    .sort_values(
        "Correlation",
        ascending=False
    )
    .head(10)
)

fig_positive = px.bar(
    positive_correlations,
    x="Feature",
    y="Correlation",
    title="Top Positive Correlations with TARGET"
)

st.plotly_chart(
    fig_positive,
    use_container_width=True
)


# =====================================================
# TOP NEGATIVE CORRELATIONS
# =====================================================

st.header("📊 Top Negative Correlations")

negative_correlations = (
    target_correlation[
        target_correlation["Correlation"] < 0
    ]
    .sort_values(
        "Correlation",
        ascending=True
    )
    .head(10)
)

fig_negative = px.bar(
    negative_correlations,
    x="Feature",
    y="Correlation",
    title="Top Negative Correlations with TARGET"
)

st.plotly_chart(
    fig_negative,
    use_container_width=True
)


# =====================================================
# CREDIT VS INCOME SCATTER PLOT
# =====================================================

st.header("📊 Credit vs Income")

fig_credit_income = px.scatter(
    df,
    x="AMT_INCOME_TOTAL",
    y="AMT_CREDIT",
    color="TARGET",
    title="Credit vs Income Scatter Plot"
)

st.plotly_chart(
    fig_credit_income,
    use_container_width=True
)


# =====================================================
# EXTERNAL SCORE VS TARGET
# =====================================================

st.header("📊 External Score vs TARGET")

external_score_target = df.melt(
    id_vars="TARGET",
    value_vars=[
        "EXT_SOURCE_1",
        "EXT_SOURCE_2",
        "EXT_SOURCE_3"
    ],
    var_name="External Score",
    value_name="Score"
)

fig_external_target = px.box(
    external_score_target,
    x="TARGET",
    y="Score",
    color="External Score",
    title="External Score vs TARGET"
)

st.plotly_chart(
    fig_external_target,
    use_container_width=True
)


# =====================================================
# IMPORTANT RISK FACTORS
# =====================================================

st.header("⚠️ Important Risk Factors")

risk_factors = []


# =====================================================
# LOW EXTERNAL CREDIT SCORE
# =====================================================

average_external_score = (
    df[
        [
            "EXT_SOURCE_1",
            "EXT_SOURCE_2",
            "EXT_SOURCE_3"
        ]
    ]
    .mean(axis=1)
)

low_external_score_default_rate = (
    df.loc[
        average_external_score
        <
        average_external_score.median(),
        "TARGET"
    ]
    .mean()
    * 100
)

risk_factors.append({
    "Risk Factor": "Low External Credit Score",
    "Default Rate %": low_external_score_default_rate
})


# =====================================================
# HIGH CREDIT-TO-INCOME RATIO
# =====================================================

high_credit_income_default_rate = (
    df.loc[
        df["Credit to Income Ratio"]
        >
        df["Credit to Income Ratio"].median(),
        "TARGET"
    ]
    .mean()
    * 100
)

risk_factors.append({
    "Risk Factor": "High Credit-to-Income Ratio",
    "Default Rate %": high_credit_income_default_rate
})


# =====================================================
# HIGH ANNUITY-TO-INCOME RATIO
# =====================================================

high_annuity_income_default_rate = (
    df.loc[
        df["Annuity to Income Ratio"]
        >
        df["Annuity to Income Ratio"].median(),
        "TARGET"
    ]
    .mean()
    * 100
)

risk_factors.append({
    "Risk Factor": "High Annuity-to-Income Ratio",
    "Default Rate %": high_annuity_income_default_rate
})


# =====================================================
# CERTAIN OCCUPATIONS
# =====================================================

occupation_default_rate = (
    df
    .groupby("OCCUPATION_TYPE")["TARGET"]
    .mean()
)

highest_risk_occupation_rate = (
    occupation_default_rate.max() * 100
)

risk_factors.append({
    "Risk Factor": "Certain Occupations",
    "Default Rate %": highest_risk_occupation_rate
})


# =====================================================
# CERTAIN INCOME TYPES
# =====================================================

income_type_default_rate = (
    df
    .groupby("NAME_INCOME_TYPE")["TARGET"]
    .mean()
)

highest_risk_income_type_rate = (
    income_type_default_rate.max() * 100
)

risk_factors.append({
    "Risk Factor": "Certain Income Types",
    "Default Rate %": highest_risk_income_type_rate
})


# =====================================================
# YOUNGER AGE GROUPS
# =====================================================

younger_age_default_rate = (
    df.loc[
        df["Age"] < df["Age"].median(),
        "TARGET"
    ]
    .mean()
    * 100
)

risk_factors.append({
    "Risk Factor": "Younger Age Groups",
    "Default Rate %": younger_age_default_rate
})


# =====================================================
# REGIONAL RISK RATING
# =====================================================

regional_risk_default_rate = (
    df
    .groupby("REGION_RATING_CLIENT")["TARGET"]
    .mean()
)

highest_regional_risk_rate = (
    regional_risk_default_rate.max() * 100
)

risk_factors.append({
    "Risk Factor": "Regional Risk Rating",
    "Default Rate %": highest_regional_risk_rate
})


# =====================================================
# EMPLOYMENT HISTORY
# =====================================================

employment_default_rate = (
    df.loc[
        df["Employment Years"]
        <
        df["Employment Years"].median(),
        "TARGET"
    ]
    .mean()
    * 100
)

risk_factors.append({
    "Risk Factor": "Employment History",
    "Default Rate %": employment_default_rate
})


# =====================================================
# DISPLAY IMPORTANT RISK FACTORS
# =====================================================

risk_factors_df = pd.DataFrame(
    risk_factors
)

st.dataframe(
    risk_factors_df,
    use_container_width=True
)