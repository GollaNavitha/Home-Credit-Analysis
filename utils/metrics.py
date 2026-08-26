import pandas as pd


def calculate_portfolio_metrics(df):

    total_customers = df["SK_ID_CURR"].nunique()

    total_applications = len(df)

    default_customers = (df["TARGET"] == 1).sum()

    non_default_customers = (df["TARGET"] == 0).sum()

    default_rate = df["TARGET"].mean() * 100

    total_credit_amount = df["AMT_CREDIT"].sum()

    average_credit_amount = df["AMT_CREDIT"].mean()

    average_customer_income = df["AMT_INCOME_TOTAL"].mean()

    average_annuity = df["AMT_ANNUITY"].mean()

    average_goods_price = df["AMT_GOODS_PRICE"].mean()

    median_income = df["AMT_INCOME_TOTAL"].median()

    median_credit_amount = df["AMT_CREDIT"].median()


    metrics = {

        "Total Customers": total_customers,

        "Total Applications": total_applications,

        "Default Customers": default_customers,

        "Non-Default Customers": non_default_customers,

        "Default Rate": default_rate,

        "Total Credit Amount": total_credit_amount,

        "Average Credit Amount": average_credit_amount,

        "Average Customer Income": average_customer_income,

        "Average Annuity": average_annuity,

        "Average Goods Price": average_goods_price,

        "Median Income": median_income,

        "Median Credit Amount": median_credit_amount

    }

    return metrics