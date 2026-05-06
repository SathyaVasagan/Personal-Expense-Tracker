from modules.analyzer import (
    calculate_totals,
    category_breakdown,
    monthly_trend
)


# ---------------- CHECK SINGLE MONTH ----------------

def is_single_month_data(df):

    if df.empty:
        return False

    unique_months = (
        df["Date"]
        .dt.to_period("M")
        .nunique()
    )

    return unique_months == 1


# ---------------- FINANCIAL HEALTH SCORE ----------------

def calculate_financial_health_score(df):

    if df.empty:

        return {
            "score": 0,
            "status": "No Data",
            "breakdown": []
        }

    score = 100

    breakdown = []

    totals = calculate_totals(df)

    total_income = totals["income"]
    total_expense = totals["expense"]
    savings = totals["savings"]

    single_month = is_single_month_data(df)

    # ---------------- SAVINGS RATE ----------------

    savings_rate = 0

    if total_income > 0:

        savings_rate = (
            (savings / total_income) * 100
        )

    if savings_rate < 0:

        score -= 40

        breakdown.append(
            "Heavy overspending detected."
        )

    elif savings_rate < 10:

        score -= 30

        breakdown.append(
            "Very low savings rate."
        )

    elif savings_rate < 20:

        score -= 20

        breakdown.append(
            "Savings rate needs improvement."
        )

    elif savings_rate < 40:

        score -= 10

        breakdown.append(
            "Moderate savings performance."
        )

    else:

        breakdown.append(
            "Strong savings performance."
        )

    # ---------------- EXPENSE RATIO ----------------

    if total_income > 0:

        expense_ratio = (
            (total_expense / total_income) * 100
        )

        if expense_ratio >= 100:

            score -= 30

            breakdown.append(
                "Expenses exceed income."
            )

        elif expense_ratio >= 85:

            score -= 20

            breakdown.append(
                "Expenses are very high."
            )

        elif expense_ratio >= 70:

            score -= 10

            breakdown.append(
                "Expenses are moderately high."
            )

        else:

            breakdown.append(
                "Expense management looks healthy."
            )

    # ---------------- CATEGORY DEPENDENCY ----------------

    category_data = category_breakdown(df)

    if not category_data.empty:

        top_amount = category_data.iloc[0]

        if total_expense > 0:

            top_percentage = (
                (top_amount / total_expense) * 100
            )

            if top_percentage >= 50:

                score -= 15

                breakdown.append(
                    "Over-dependence on one spending category."
                )

            elif top_percentage >= 35:

                score -= 8

                breakdown.append(
                    "Spending concentration is slightly high."
                )

            else:

                breakdown.append(
                    "Spending distribution is balanced."
                )

    # ---------------- MONTHLY TREND ----------------

    if not single_month:

        trend_df = monthly_trend(df)

        if len(trend_df) >= 2:

            latest = trend_df.iloc[-1]["Amount"]

            previous = trend_df.iloc[-2]["Amount"]

            if previous > 0:

                change = (
                    ((latest - previous) / previous) * 100
                )

                if change > 25:

                    score -= 15

                    breakdown.append(
                        "Expenses are rising rapidly."
                    )

                elif change > 10:

                    score -= 8

                    breakdown.append(
                        "Expenses increased this month."
                    )

                elif change < -10:

                    breakdown.append(
                        "Monthly spending improved."
                    )

    # ---------------- SCORE LIMIT ----------------

    score = max(
        0,
        min(100, int(score))
    )

    # ---------------- STATUS ----------------

    if score >= 85:

        status = "Excellent"

    elif score >= 70:

        status = "Good"

    elif score >= 50:

        status = "Average"

    elif score >= 30:

        status = "Poor"

    else:

        status = "Critical"

    return {
        "score": score,
        "status": status,
        "breakdown": breakdown
    }


# ---------------- RULE-BASED INSIGHTS ----------------

def generate_rule_based_insights(df):

    insights = []

    if df.empty:
        return insights

    totals = calculate_totals(df)

    total_income = totals["income"]
    total_expense = totals["expense"]
    savings = totals["savings"]

    single_month = is_single_month_data(df)

    # ---------------- SAVINGS INSIGHT ----------------

    if total_income > 0:

        savings_rate = (
            (savings / total_income) * 100
        )

        if savings_rate < 20:

            insights.append(
                f"Your savings rate is only {savings_rate:.1f}%. Consider reducing non-essential spending."
            )

        elif savings_rate < 40:

            insights.append(
                f"Your savings rate is moderate at {savings_rate:.1f}%. Small spending cuts can improve long-term savings."
            )

        else:

            insights.append(
                f"You are saving {savings_rate:.1f}% of your income. Your current spending is well controlled."
            )

    # ---------------- CATEGORY ANALYSIS ----------------

    category_data = category_breakdown(df)

    if not category_data.empty:

        top_category = category_data.index[0]

        top_amount = category_data.iloc[0]

        if total_expense > 0:

            top_percentage = (
                (top_amount / total_expense) * 100
            )

            if top_percentage >= 50:

                insights.append(
                    f"{top_category} accounts for {top_percentage:.1f}% of your total expenses. Review this category for possible reductions."
                )

            else:

                insights.append(
                    f"{top_category} is currently your highest spending category at {top_percentage:.1f}% of expenses."
                )

    # ---------------- MONTHLY TREND ----------------

    if not single_month:

        trend_df = monthly_trend(df)

        if len(trend_df) >= 2:

            latest = trend_df.iloc[-1]["Amount"]

            previous = trend_df.iloc[-2]["Amount"]

            if previous > 0:

                change = (
                    ((latest - previous) / previous) * 100
                )

                if change > 15:

                    insights.append(
                        f"Monthly spending increased by {change:.1f}% compared to last month. Check for unusual expenses."
                    )

                elif change > 5:

                    insights.append(
                        f"Your expenses slightly increased by {change:.1f}% this month."
                    )

                elif change < -15:

                    insights.append(
                        f"Your expenses dropped significantly by {abs(change):.1f}%. Your spending control has improved."
                    )

                elif change < -5:

                    insights.append(
                        f"Your expenses decreased by {abs(change):.1f}% this month."
                    )

    return insights