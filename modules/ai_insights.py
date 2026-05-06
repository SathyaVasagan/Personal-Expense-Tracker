import os
import re

import streamlit as st
import pandas as pd

from io import StringIO

from groq import Groq

from modules.analyzer import (
    calculate_totals,
    category_breakdown,
    monthly_trend,
    top_expenses
)


GROQ_API_KEY = os.getenv(
    "GROQ_API_KEY"
)


# ---------------- CLEAN AI OUTPUT ----------------

def clean_ai_response(text):

    # Remove markdown symbols
    text = re.sub(
        r"[*#`]",
        "",
        text
    )

    # Remove extra blank lines
    lines = [
        line.strip()
        for line in text.split("\n")
        if line.strip()
    ]

    return "\n".join(lines)


# ---------------- FORMAT TOP EXPENSES ----------------

def format_top_expenses(expense_df):

    if expense_df.empty:
        return "No expense data available."

    formatted_text = ""

    for _, row in expense_df.iterrows():

        formatted_text += (
            f"- {row['Category']} | "
            f"Rs. {row['Amount']:.2f} | "
            f"{row['Description']}\n"
        )

    return formatted_text


# ---------------- AI INSIGHTS ----------------

@st.cache_data(show_spinner=False)
def generate_ai_insights(df_json):

    df = pd.read_json(
        StringIO(df_json)
    )

    if df.empty:
        return "No financial data available."

    try:

        client = Groq(
            api_key=GROQ_API_KEY
        )

        # ---------------- TOTALS ----------------

        totals = calculate_totals(df)

        total_income = totals["income"]

        total_expense = totals["expense"]

        savings = totals["savings"]

        # ---------------- SAVINGS RATE ----------------

        savings_rate = 0

        if total_income > 0:

            savings_rate = (
                (savings / total_income) * 100
            )

        # ---------------- CATEGORY BREAKDOWN ----------------

        category_data = category_breakdown(df)

        category_text = ""

        top_category = "N/A"

        top_category_percent = 0

        if not category_data.empty:

            top_category = category_data.index[0]

            top_amount = category_data.iloc[0]

            if total_expense > 0:

                top_category_percent = (
                    (top_amount / total_expense) * 100
                )

        for category, amount in category_data.items():

            category_text += (
                f"- {category}: Rs. {amount:.2f}\n"
            )

        # ---------------- MONTHLY TREND ----------------

        trend_data = monthly_trend(df)

        trend_summary = (
            "Trend analysis unavailable."
        )

        if len(trend_data) >= 2:

            latest = trend_data.iloc[-1]["Amount"]

            previous = trend_data.iloc[-2]["Amount"]

            if previous > 0:

                change = (
                    ((latest - previous) / previous) * 100
                )

                if change > 0:

                    trend_summary = (
                        f"Monthly expenses increased by {change:.1f}% compared to the previous month."
                    )

                else:

                    trend_summary = (
                        f"Monthly expenses decreased by {abs(change):.1f}% compared to the previous month."
                    )

        # ---------------- TOP EXPENSES ----------------

        top_expense_data = top_expenses(
            df,
            limit=5
        )

        top_expense_text = format_top_expenses(
            top_expense_data
        )

        # ---------------- TRANSACTION COUNTS ----------------

        total_transactions = len(df)

        expense_transactions = len(
            df[df["Type"] == "Expense"]
        )

        income_transactions = len(
            df[df["Type"] == "Income"]
        )

        # ---------------- PROMPT ----------------

        prompt = f"""
You are a senior AI financial analyst.

Perform a detailed financial analysis using the provided data.

Your analysis must be practical, personalized, and highly specific to the user's financial behavior.

Financial Summary:
- Total Income: Rs. {total_income:.2f}
- Total Expenses: Rs. {total_expense:.2f}
- Total Savings: Rs. {savings:.2f}
- Savings Rate: {savings_rate:.1f}%
- Total Transactions: {total_transactions}
- Expense Transactions: {expense_transactions}
- Income Transactions: {income_transactions}

Top Spending Category:
- {top_category} ({top_category_percent:.1f}% of total expenses)

Category Breakdown:
{category_text}

Monthly Trend:
{trend_summary}

Largest Expenses:
{top_expense_text}

Your tasks:

1. Analyze spending behavior in detail
2. Identify unhealthy financial patterns
3. Mention positive financial habits
4. Detect risky spending categories
5. Analyze savings quality
6. Explain spending concentration
7. Mention possible financial improvements
8. Give personalized recommendations
9. Mention financial strengths and weaknesses
10. Provide realistic actions for better financial health

Rules:
- Use professional language
- Use short readable paragraphs
- Do not use markdown
- Do not use emojis
- Do not use special characters
- Keep output detailed but clean
- Make the analysis feel human and intelligent
- Avoid generic financial advice
- Every insight must be based on actual data
"""

        # ---------------- AI RESPONSE ----------------

        response = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0.5,

            max_tokens=900
        )

        raw_output = (
            response
            .choices[0]
            .message.content
        )

        cleaned_output = clean_ai_response(
            raw_output
        )

        return cleaned_output

    except Exception as e:

        return (
            f"AI insights unavailable: {e}"
        )