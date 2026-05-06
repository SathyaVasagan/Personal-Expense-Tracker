import pandas as pd


def calculate_totals(df):
    """
    Calculates income, expense, and savings.
    """

    income = df[df["Type"] == "Income"]["Amount"].sum()

    expense = df[df["Type"] == "Expense"]["Amount"].sum()

    savings = income - expense

    return {
        "income": income,
        "expense": expense,
        "savings": savings
    }


def category_breakdown(df):
    """
    Returns category-wise expense totals.
    """

    expense_df = df[df["Type"] == "Expense"]

    return (
        expense_df
        .groupby("Category")["Amount"]
        .sum()
        .sort_values(ascending=False)
    )


def monthly_trend(df):
    """
    Returns monthly expense trend.
    """

    expense_df = df[
        df["Type"] == "Expense"
    ].copy()

    expense_df["Month"] = (
        expense_df["Date"]
        .dt.strftime("%b %Y")
    )

    trend = (
        expense_df
        .groupby("Month")["Amount"]
        .sum()
        .reset_index()
    )

    return trend


def top_expenses(df, limit=5):
    """
    Returns highest expenses.
    """

    expense_df = df[df["Type"] == "Expense"]

    return (
        expense_df
        .sort_values(by="Amount", ascending=False)
        .head(limit)
    )


def filter_data(
    df,
    selected_category=None,
    start_date=None,
    end_date=None
):
    """
    Filters data based on category and date.
    """

    filtered_df = df.copy()

    if selected_category and selected_category != "All":

        filtered_df = filtered_df[
            filtered_df["Category"] == selected_category
        ]

    if start_date:

        filtered_df = filtered_df[
            filtered_df["Date"] >= pd.to_datetime(start_date)
        ]

    if end_date:

        filtered_df = filtered_df[
            filtered_df["Date"] <= pd.to_datetime(end_date)
        ]

    return filtered_df


# ---------------- MONTH FILTER ----------------

def filter_by_month(df, selected_month):

    if selected_month == "Overall":
        return df

    filtered_df = df.copy()

    filtered_df["Month"] = (
        filtered_df["Date"]
        .dt.strftime("%b %Y")
    )

    filtered_df = filtered_df[
        filtered_df["Month"] == selected_month
    ]

    return filtered_df


# ---------------- GET AVAILABLE MONTHS ----------------

def get_available_months(df):

    if df.empty:
        return ["Overall"]

    months = (
        df["Date"]
        .dt.strftime("%b %Y")
        .unique()
        .tolist()
    )

    months = sorted(
        months,
        reverse=True
    )

    return ["Overall"] + months