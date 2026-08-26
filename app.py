import streamlit as st

from utils.data_loader import load_data

df = load_data("data/application_train.csv")
# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Home Credit Default Risk Dashboard",
    page_icon="🏦",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("🏦 Home Credit Default Risk Dashboard")

st.markdown("""
Welcome to the **Home Credit Default Risk Analytics Dashboard**.

This project analyzes loan applicants and identifies patterns
associated with customer default risk.

The dashboard helps understand customer profiles,
financial characteristics, credit behavior, and factors
influencing payment difficulties.
""")


# =====================================================
# DASHBOARD OVERVIEW
# =====================================================

with st.expander("📋 Dashboard Overview", expanded=True):

    st.write("""
### Available Pages

1. Executive Overview
2. Data Quality
3. Missing Value Analysis
4. Outlier Analysis
5. Customer Demographics
6. Income Analysis
7. Employment Analysis
8. Family & Housing Analysis
9. Loan Application Analysis
10. Credit Affordability
11. Default Risk EDA
12. Risk Factor Analysis
13. Bureau Credit History
14. Bureau Balance Analysis
15. Previous Applications
16. POS Cash Analysis
17. Installment Payment Analysis
18. Credit Card Analysis
19. Customer Risk Segmentation
20. Executive Insights & Recommendations
""")


# =====================================================
# DATASET INFORMATION
# =====================================================

with st.expander("📊 Dataset Information"):

    st.write("""
### Dataset

**Source:** Home Credit Default Risk Dataset

### Target Variable

- TARGET = 0 → Customer repaid loan successfully
- TARGET = 1 → Customer faced payment difficulties

### Dataset Categories

- Customer Demographics
- Income Information
- Credit Information
- Employment Information
- Family Information
- Housing Information
- External Credit Scores
- Regional Characteristics
""")


# =====================================================
# BUSINESS PROBLEM
# =====================================================

with st.expander("🎯 Business Problem"):

    st.write("""
Home Credit provides loans to individuals with limited
credit history.

The objective is to analyze applicant characteristics
and identify customers who may face payment difficulties.

This dashboard helps:

✅ Understand customer demographics

✅ Explore financial behavior

✅ Analyze loan portfolio characteristics

✅ Identify high-risk customer groups

✅ Support data-driven lending decisions
""")


# =====================================================
# TECHNOLOGY STACK
# =====================================================

with st.expander("⚙️ Technology Stack"):

    st.write("""
### Tools Used

- Python
- Pandas
- NumPy
- Plotly
- Streamlit
- Scikit-Learn
- Data Visualization
- Exploratory Data Analysis (EDA)
""")


# =====================================================
# DATASET SUMMARY
# =====================================================

st.header("📈 Dataset Summary")


try:

    df = load_data(
        "data/application_train.csv"
    )

    total_records = len(df)

    total_features = len(df.columns)

    default_rate = (
        df["TARGET"].mean() * 100
    )

    missing_rate = (
        df.isnull().sum().sum()
        /
        (df.shape[0] * df.shape[1])
        * 100
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Records",
        f"{total_records:,}"
    )

    col2.metric(
        "Total Features",
        total_features
    )

    col3.metric(
        "Default Rate",
        f"{default_rate:.2f}%"
    )

    col4.metric(
        "Missing Values",
        f"{missing_rate:.2f}%"
    )


except Exception as e:

    st.error(
        f"Error Loading Dataset: {e}"
    )


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption(
    "Home Credit Default Risk Dashboard • "
    "Built using Streamlit and Python"
)