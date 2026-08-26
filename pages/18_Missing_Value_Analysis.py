import streamlit as st
import pandas as pd
import plotly.express as px

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Missing Value Analysis",
    page_icon="🔍",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("🔍 Missing Value Analysis")

st.write(
    "Understand data quality before building machine-learning models."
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
# MISSING VALUE CALCULATIONS
# =====================================================

total_rows = df.shape[0]

total_columns = df.shape[1]

total_missing_values = df.isna().sum().sum()

columns_with_missing_values = (
    df.isna().sum() > 0
).sum()

columns_above_50_percent = (
    (
        df.isna().mean() * 100
    ) > 50
).sum()


# =====================================================
# KPI CARDS
# =====================================================

st.header("📊 KPI Cards")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Total Rows",
    f"{total_rows:,}"
)

col2.metric(
    "Total Columns",
    f"{total_columns:,}"
)

col3.metric(
    "Total Missing Values",
    f"{total_missing_values:,}"
)

col4.metric(
    "Columns with Missing Values",
    f"{columns_with_missing_values:,}"
)

col5.metric(
    "Columns with >50% Missing Data",
    f"{columns_above_50_percent:,}"
)


# =====================================================
# MISSING VALUE SUMMARY
# =====================================================

missing_summary = pd.DataFrame({
    "Column": df.columns,
    "Missing Count": df.isna().sum().values,
    "Missing %": (
        df.isna().mean() * 100
    ).values,
    "Data Type": df.dtypes.astype(str).values
})

missing_summary = (
    missing_summary[
        missing_summary["Missing Count"] > 0
    ]
    .sort_values(
        "Missing Count",
        ascending=False
    )
)


# =====================================================
# TOP 20 COLUMNS WITH MISSING VALUES
# =====================================================

st.header("📊 Top 20 Columns with Missing Values")

top_20_missing = (
    missing_summary
    .head(20)
)

fig_top_missing = px.bar(
    top_20_missing,
    x="Missing Count",
    y="Column",
    orientation="h",
    title="Top 20 Columns with Missing Values"
)

st.plotly_chart(
    fig_top_missing,
    use_container_width=True
)


# =====================================================
# MISSING PERCENTAGE BY COLUMN
# =====================================================

st.header("📊 Missing Percentage by Column")

fig_missing_percentage = px.bar(
    missing_summary,
    x="Column",
    y="Missing %",
    title="Missing Percentage by Column"
)

st.plotly_chart(
    fig_missing_percentage,
    use_container_width=True
)


# =====================================================
# MISSING VALUES HEATMAP
# =====================================================

st.header("📊 Missing Values Heatmap")

missing_heatmap_data = (
    df
    .isna()
    .astype(int)
    .head(500)
)

fig_heatmap = px.imshow(
    missing_heatmap_data,
    title="Missing Values Heatmap"
)

st.plotly_chart(
    fig_heatmap,
    use_container_width=True
)


# =====================================================
# MISSING VALUES BY DATA TYPE
# =====================================================

st.header("📊 Missing Values by Data Type")

missing_by_dtype = (
    missing_summary
    .groupby("Data Type")["Missing Count"]
    .sum()
    .reset_index()
)

fig_dtype = px.bar(
    missing_by_dtype,
    x="Data Type",
    y="Missing Count",
    title="Missing Values by Data Type"
)

st.plotly_chart(
    fig_dtype,
    use_container_width=True
)


# =====================================================
# MISSING VALUE TABLE
# =====================================================

st.header("📋 Missing Value Table")

st.dataframe(
    missing_summary,
    use_container_width=True
)


# =====================================================
# IMPORTANT ACTIONS
# =====================================================

st.header("⚙️ Important Actions")

action_data = missing_summary.copy()

action_data["Action"] = "Fill with Median"

for index, row in action_data.iterrows():

    column = row["Column"]

    missing_percentage = row["Missing %"]

    dtype = df[column].dtype

    if missing_percentage > 50:
        action_data.loc[index, "Action"] = "Drop"

    elif pd.api.types.is_numeric_dtype(dtype):
        action_data.loc[index, "Action"] = "Fill with Median"

    else:
        action_data.loc[index, "Action"] = 'Fill with "Unknown"'


st.dataframe(
    action_data[
        [
            "Column",
            "Missing Count",
            "Missing %",
            "Data Type",
            "Action"
        ]
    ],
    use_container_width=True
)