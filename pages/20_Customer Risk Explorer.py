import streamlit as st
import pandas as pd

from utils.data_loader import load_data


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Customer Risk Explorer",
    page_icon="🔎",
    layout="wide"
)


# =====================================================
# TITLE
# =====================================================

st.title("🔎 Customer Risk Explorer")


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

df["Age"] = df["DAYS_BIRTH"].abs() / 365

df["Employment Years"] = (
    df["DAYS_EMPLOYED"]
    .replace(365243, pd.NA)
    .abs()
    / 365
)

df["Credit-to-Income Ratio"] = (
    df["AMT_CREDIT"]
    /
    df["AMT_INCOME_TOTAL"]
)

df["Annuity-to-Income Ratio"] = (
    df["AMT_ANNUITY"]
    /
    df["AMT_INCOME_TOTAL"]
)

df["Credit-to-Goods Ratio"] = (
    df["AMT_CREDIT"]
    /
    df["AMT_GOODS_PRICE"]
)

df["Average External Score"] = df[
    [
        "EXT_SOURCE_1",
        "EXT_SOURCE_2",
        "EXT_SOURCE_3"
    ]
].mean(axis=1)


# =====================================================
# SEARCH USING SK_ID_CURR
# =====================================================

st.header("🔍 Search Customer")

customer_id = st.text_input(
    "Enter SK_ID_CURR"
)


# =====================================================
# FILTERS
# =====================================================

st.sidebar.header("Filters")


target_options = st.sidebar.multiselect(
    "TARGET",
    options=sorted(df["TARGET"].dropna().unique()),
    default=sorted(df["TARGET"].dropna().unique())
)


gender_options = st.sidebar.multiselect(
    "Gender",
    options=sorted(df["CODE_GENDER"].dropna().unique()),
    default=sorted(df["CODE_GENDER"].dropna().unique())
)


age_range = st.sidebar.slider(
    "Age",
    min_value=int(df["Age"].min()),
    max_value=int(df["Age"].max()),
    value=(
        int(df["Age"].min()),
        int(df["Age"].max())
    )
)


income_type_options = st.sidebar.multiselect(
    "Income Type",
    options=sorted(df["NAME_INCOME_TYPE"].dropna().unique()),
    default=sorted(df["NAME_INCOME_TYPE"].dropna().unique())
)


education_options = st.sidebar.multiselect(
    "Education",
    options=sorted(df["NAME_EDUCATION_TYPE"].dropna().unique()),
    default=sorted(df["NAME_EDUCATION_TYPE"].dropna().unique())
)


occupation_options = st.sidebar.multiselect(
    "Occupation",
    options=sorted(df["OCCUPATION_TYPE"].dropna().unique()),
    default=sorted(df["OCCUPATION_TYPE"].dropna().unique())
)


contract_options = st.sidebar.multiselect(
    "Contract Type",
    options=sorted(df["NAME_CONTRACT_TYPE"].dropna().unique()),
    default=sorted(df["NAME_CONTRACT_TYPE"].dropna().unique())
)


housing_options = st.sidebar.multiselect(
    "Housing Type",
    options=sorted(df["NAME_HOUSING_TYPE"].dropna().unique()),
    default=sorted(df["NAME_HOUSING_TYPE"].dropna().unique())
)


car_options = st.sidebar.multiselect(
    "Car Ownership",
    options=sorted(df["FLAG_OWN_CAR"].dropna().unique()),
    default=sorted(df["FLAG_OWN_CAR"].dropna().unique())
)


property_options = st.sidebar.multiselect(
    "Property Ownership",
    options=sorted(df["FLAG_OWN_REALTY"].dropna().unique()),
    default=sorted(df["FLAG_OWN_REALTY"].dropna().unique())
)


income_range = st.sidebar.slider(
    "Income Range",
    min_value=float(df["AMT_INCOME_TOTAL"].min()),
    max_value=float(df["AMT_INCOME_TOTAL"].max()),
    value=(
        float(df["AMT_INCOME_TOTAL"].min()),
        float(df["AMT_INCOME_TOTAL"].max())
    )
)


credit_range = st.sidebar.slider(
    "Credit Range",
    min_value=float(df["AMT_CREDIT"].min()),
    max_value=float(df["AMT_CREDIT"].max()),
    value=(
        float(df["AMT_CREDIT"].min()),
        float(df["AMT_CREDIT"].max())
    )
)


# =====================================================
# APPLY FILTERS
# =====================================================

filtered_df = df[
    (df["TARGET"].isin(target_options))
    &
    (df["CODE_GENDER"].isin(gender_options))
    &
    (df["Age"].between(age_range[0], age_range[1]))
    &
    (df["NAME_INCOME_TYPE"].isin(income_type_options))
    &
    (df["NAME_EDUCATION_TYPE"].isin(education_options))
    &
    (df["OCCUPATION_TYPE"].isin(occupation_options))
    &
    (df["NAME_CONTRACT_TYPE"].isin(contract_options))
    &
    (df["NAME_HOUSING_TYPE"].isin(housing_options))
    &
    (df["FLAG_OWN_CAR"].isin(car_options))
    &
    (df["FLAG_OWN_REALTY"].isin(property_options))
    &
    (
        df["AMT_INCOME_TOTAL"].between(
            income_range[0],
            income_range[1]
        )
    )
    &
    (
        df["AMT_CREDIT"].between(
            credit_range[0],
            credit_range[1]
        )
    )
].copy()


# =====================================================
# CUSTOMER RISK PROFILE
# =====================================================

if customer_id:

    try:

        customer_id = int(customer_id)

        customer = df[
            df["SK_ID_CURR"] == customer_id
        ]

        if customer.empty:

            st.warning("Customer ID not found.")

        else:

            customer = customer.iloc[0]

            st.header("Customer Risk Profile")


            # CUSTOMER INFORMATION

            profile_df = pd.DataFrame({

                "Information": [

                    "Customer ID",
                    "TARGET",
                    "Age",
                    "Gender",
                    "Income",
                    "Credit Amount",
                    "Annuity",
                    "Education",
                    "Occupation",
                    "Family Status",
                    "Number of Children",
                    "Housing Type"
                ],

                "Value": [

                    customer["SK_ID_CURR"],
                    customer["TARGET"],
                    customer["Age"],
                    customer["CODE_GENDER"],
                    customer["AMT_INCOME_TOTAL"],
                    customer["AMT_CREDIT"],
                    customer["AMT_ANNUITY"],
                    customer["NAME_EDUCATION_TYPE"],
                    customer["OCCUPATION_TYPE"],
                    customer["NAME_FAMILY_STATUS"],
                    customer["CNT_CHILDREN"],
                    customer["NAME_HOUSING_TYPE"]
                ]
            })

            st.dataframe(
                profile_df,
                use_container_width=True
            )


            # EXTERNAL SCORES

            st.subheader("External Scores")

            external_scores = pd.DataFrame({

                "External Score": [

                    "EXT_SOURCE_1",
                    "EXT_SOURCE_2",
                    "EXT_SOURCE_3"
                ],

                "Value": [

                    customer["EXT_SOURCE_1"],
                    customer["EXT_SOURCE_2"],
                    customer["EXT_SOURCE_3"]
                ]
            })

            st.dataframe(
                external_scores,
                use_container_width=True
            )


            # CALCULATED RISK INDICATORS

            st.subheader("Calculated Risk Indicators")

            risk_indicators = pd.DataFrame({

                "Risk Indicator": [

                    "Credit-to-Income Ratio",
                    "Annuity-to-Income Ratio",
                    "Credit-to-Goods Ratio",
                    "Employment Years",
                    "Average External Score"
                ],

                "Value": [

                    customer["Credit-to-Income Ratio"],
                    customer["Annuity-to-Income Ratio"],
                    customer["Credit-to-Goods Ratio"],
                    customer["Employment Years"],
                    customer["Average External Score"]
                ]
            })

            st.dataframe(
                risk_indicators,
                use_container_width=True
            )


    except ValueError:

        st.warning(
            "Please enter a valid numeric SK_ID_CURR."
        )


# =====================================================
# DATA TABLE
# =====================================================

st.header("📋 Filtered Applicant Records")

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=500
)


# =====================================================
# DOWNLOAD FILTERED CUSTOMERS
# =====================================================

filtered_csv = (
    filtered_df
    .to_csv(index=False)
    .encode("utf-8")
)

st.download_button(
    "Download Filtered Customers",
    filtered_csv,
    "filtered_customers.csv",
    "text/csv"
)


# =====================================================
# DOWNLOAD DEFAULT CUSTOMERS
# =====================================================

default_customers = df[
    df["TARGET"] == 1
]

default_csv = (
    default_customers
    .to_csv(index=False)
    .encode("utf-8")
)

st.download_button(
    "Download Default Customers",
    default_csv,
    "default_customers.csv",
    "text/csv"
)


# =====================================================
# HIGH-RISK CUSTOMERS
# =====================================================

high_risk_customers = df[
    (
        df["Credit-to-Income Ratio"]
        >
        df["Credit-to-Income Ratio"].median()
    )
    &
    (
        df["Annuity-to-Income Ratio"]
        >
        df["Annuity-to-Income Ratio"].median()
    )
    &
    (
        df["Average External Score"]
        <
        df["Average External Score"].median()
    )
]


# =====================================================
# DOWNLOAD HIGH-RISK CUSTOMERS
# =====================================================

high_risk_csv = (
    high_risk_customers
    .to_csv(index=False)
    .encode("utf-8")
)

st.download_button(
    "Download High-Risk Customers",
    high_risk_csv,
    "high_risk_customers.csv",
    "text/csv"
)


# =====================================================
# SUMMARY CSV
# =====================================================

summary_df = pd.DataFrame({

    "Metric": [

        "Total Applications",
        "Default Customers",
        "Non-Default Customers",
        "Default Rate",
        "Average Income",
        "Average Credit",
        "Average Annuity",
        "Average Age"
    ],

    "Value": [

        len(df),

        (df["TARGET"] == 1).sum(),

        (df["TARGET"] == 0).sum(),

        (
            (df["TARGET"] == 1).sum()
            /
            len(df)
            * 100
        ),

        df["AMT_INCOME_TOTAL"].mean(),

        df["AMT_CREDIT"].mean(),

        df["AMT_ANNUITY"].mean(),

        df["Age"].mean()
    ]
})


summary_csv = (
    summary_df
    .to_csv(index=False)
    .encode("utf-8")
)

st.download_button(
    "Download Summary CSV",
    summary_csv,
    "summary.csv",
    "text/csv"
)