import json
import os
import pandas as pd

BUDGET_FILE = "data/budgets.json"


def initialize_budget_file():

    if not os.path.exists("data"):
        os.makedirs("data")

    if not os.path.exists(BUDGET_FILE):

        with open(BUDGET_FILE, "w") as f:
            json.dump({}, f)


def load_budgets():

    initialize_budget_file()

    with open(BUDGET_FILE, "r") as f:
        return json.load(f)


def save_budgets(budgets):

    with open(BUDGET_FILE, "w") as f:
        json.dump(budgets, f, indent=4)


# ---------------- SET / UPDATE BUDGET ----------------

def set_budget(category, amount):

    budgets = load_budgets()

    budgets[category] = amount

    save_budgets(budgets)


# ---------------- DELETE BUDGET ----------------

def delete_budget(category):

    budgets = load_budgets()

    if category in budgets:

        del budgets[category]

        save_budgets(budgets)


# ---------------- CURRENT MONTH FILTER ----------------

def get_current_month_expenses(df):

    if df.empty:
        return df

    current_date = pd.Timestamp.now()

    expense_df = df[

        (df["Type"] == "Expense")

    ].copy()

    expense_df["YearMonth"] = (
        expense_df["Date"]
        .dt.to_period("M")
    )

    current_month = current_date.to_period("M")

    filtered_df = expense_df[
        expense_df["YearMonth"] == current_month
    ]

    return filtered_df


# ---------------- CALCULATE MONTHLY USAGE ----------------

def calculate_budget_usage(df):

    budgets = load_budgets()

    results = []

    monthly_expenses = get_current_month_expenses(df)

    for category, budget_amount in budgets.items():

        # Skip income categories
        if category.lower() == "salary":
            continue

        category_expense = (
            monthly_expenses[
                monthly_expenses["Category"] == category
            ]["Amount"]
            .sum()
        )

        remaining = budget_amount - category_expense

        percentage_used = 0

        if budget_amount > 0:

            percentage_used = (
                (category_expense / budget_amount) * 100
            )

        results.append({

            "Category": category,

            "Budget": budget_amount,

            "Spent": category_expense,

            "Remaining": remaining,

            "Used %": round(percentage_used, 1)
        })

    return results


# ---------------- ALERTS ----------------

def generate_budget_alerts(df):

    alerts = []

    usage_data = calculate_budget_usage(df)

    for item in usage_data:

        if item["Used %"] >= 100:

            alerts.append(
                f"🚨 {item['Category']} budget exceeded this month."
            )

        elif item["Used %"] >= 80:

            alerts.append(
                f"⚠️ {item['Category']} budget is {item['Used %']}% used this month."
            )

    return alerts