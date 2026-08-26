import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="External Credit Score Analysis",
    page_icon="📊",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("📊 External Credit Score Analysis")

st.write(
    "Analyze external credit scores and their relationship with TARGET."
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
# DERIVED FEATURE
# =====================================================

df["Average External Score"] = (
    df[
        [
            "EXT_SOURCE_1",
            "EXT_SOURCE_2",
            "EXT_SOURCE_3"
        ]
    ]
    .mean(axis=1)
)


# =====================================================
# KPI CALCULATIONS
# =====================================================

average_ext_1 = df["EXT_SOURCE_1"].mean()

average_ext_2 = df["EXT_SOURCE_2"].mean()

average_ext_3 = df["EXT_SOURCE_3"].mean()

missing_external_score_records = (
    df[
        [
            "EXT_SOURCE_1",
            "EXT_SOURCE_2",
            "EXT_SOURCE_3"
        ]
    ]
    .isna()
    .any(axis=1)
    .sum()
)


# =====================================================
# KPI CARDS
# =====================================================

st.header("📊 KPI Cards")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Average EXT_SOURCE_1",
    f"{average_ext_1:.4f}"
)

col2.metric(
    "Average EXT_SOURCE_2",
    f"{average_ext_2:.4f}"
)

col3.metric(
    "Average EXT_SOURCE_3",
    f"{average_ext_3:.4f}"
)

col4.metric(
    "Missing External Score Records",
    f"{missing_external_score_records:,}"
)


# =====================================================
# EXT_SOURCE_1 DISTRIBUTION
# =====================================================

st.header("📊 EXT_SOURCE_1 Distribution")

fig_ext_1 = px.histogram(
    df,
    x="EXT_SOURCE_1",
    title="EXT_SOURCE_1 Distribution"
)

st.plotly_chart(
    fig_ext_1,
    use_container_width=True
)


# =====================================================
# EXT_SOURCE_2 DISTRIBUTION
# =====================================================

st.header("📊 EXT_SOURCE_2 Distribution")

fig_ext_2 = px.histogram(
    df,
    x="EXT_SOURCE_2",
    title="EXT_SOURCE_2 Distribution"
)

st.plotly_chart(
    fig_ext_2,
    use_container_width=True
)


# =====================================================
# EXT_SOURCE_3 DISTRIBUTION
# =====================================================

st.header("📊 EXT_SOURCE_3 Distribution")

fig_ext_3 = px.histogram(
    df,
    x="EXT_SOURCE_3",
    title="EXT_SOURCE_3 Distribution"
)

st.plotly_chart(
    fig_ext_3,
    use_container_width=True
)


# =====================================================
# EXTERNAL SCORES BY TARGET
# =====================================================

st.header("📊 External Scores by TARGET")

external_scores_target = df.melt(
    id_vars="TARGET",
    value_vars=[
        "EXT_SOURCE_1",
        "EXT_SOURCE_2",
        "EXT_SOURCE_3"
    ],
    var_name="External Score",
    value_name="Score"
)

fig_target_scores = px.box(
    external_scores_target,
    x="TARGET",
    y="Score",
    color="External Score",
    title="External Scores by TARGET"
)

st.plotly_chart(
    fig_target_scores,
    use_container_width=True
)


# =====================================================
# EXT_SOURCE_1 VS EXT_SOURCE_2
# =====================================================

st.header("📊 EXT_SOURCE_1 vs EXT_SOURCE_2")

fig_ext_1_2 = px.scatter(
    df,
    x="EXT_SOURCE_1",
    y="EXT_SOURCE_2",
    color="TARGET",
    title="EXT_SOURCE_1 vs EXT_SOURCE_2"
)

st.plotly_chart(
    fig_ext_1_2,
    use_container_width=True
)


# =====================================================
# EXT_SOURCE_2 VS EXT_SOURCE_3
# =====================================================

st.header("📊 EXT_SOURCE_2 vs EXT_SOURCE_3")

fig_ext_2_3 = px.scatter(
    df,
    x="EXT_SOURCE_2",
    y="EXT_SOURCE_3",
    color="TARGET",
    title="EXT_SOURCE_2 vs EXT_SOURCE_3"
)

st.plotly_chart(
    fig_ext_2_3,
    use_container_width=True
)


# =====================================================
# EXTERNAL SCORE VS DEFAULT RATE
# =====================================================

st.header("📊 External Score vs Default Rate")

score_data = df[
    [
        "Average External Score",
        "TARGET"
    ]
].dropna()

score_data["Score Group"] = pd.qcut(
    score_data["Average External Score"],
    q=10,
    duplicates="drop"
)

default_rate_score = (
    score_data
    .groupby(
        "Score Group",
        observed=False
    )["TARGET"]
    .mean()
    .reset_index()
)

default_rate_score["Default Rate %"] = (
    default_rate_score["TARGET"] * 100
)

default_rate_score["Score Group"] = (
    default_rate_score["Score Group"].astype(str)
)

fig_score_default = px.bar(
    default_rate_score,
    x="Score Group",
    y="Default Rate %",
    title="External Score vs Default Rate"
)

st.plotly_chart(
    fig_score_default,
    use_container_width=True
)


# =====================================================
# HIGH VS LOW EXTERNAL SCORE
# =====================================================

st.header("📊 High External Score vs Low External Score")

comparison_data = df[
    [
        "Average External Score",
        "TARGET"
    ]
].dropna()

median_score = comparison_data[
    "Average External Score"
].median()

comparison_data["External Score Group"] = (
    comparison_data["Average External Score"]
    .apply(
        lambda x: "Low External Score"
        if x < median_score
        else "High External Score"
    )
)

high_low_default = (
    comparison_data
    .groupby("External Score Group")["TARGET"]
    .mean()
    .reset_index()
)

high_low_default["Default Rate %"] = (
    high_low_default["TARGET"] * 100
)

fig_high_low = px.bar(
    high_low_default,
    x="External Score Group",
    y="Default Rate %",
    title="High External Score vs Low External Score Default Rate"
)

st.plotly_chart(
    fig_high_low,
    use_container_width=True
)