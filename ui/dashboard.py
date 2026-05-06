import streamlit as st

from modules.analyzer import (
    calculate_totals,
    category_breakdown,
    monthly_trend,
    top_expenses,
    filter_by_month,
    get_available_months
)

from modules.insights import (
    generate_rule_based_insights,
    calculate_financial_health_score
)

from modules.ai_insights import (
    generate_ai_insights
)

from modules.budget import (
    calculate_budget_usage,
    generate_budget_alerts
)

from modules.report_generator import (
    generate_financial_report
)

from ui.charts import (
    show_category_chart,
    show_monthly_trend_chart,
    show_top_expenses_chart
)


# ---------------- CUSTOM STYLING ----------------

st.markdown("""
<style>

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

div[data-testid="stMetric"] {
    background-color: #111827;
    border: 1px solid #1f2937;
    padding: 16px;
    border-radius: 14px;
}

div[data-testid="stDataFrame"] {
    border-radius: 14px;
    overflow: hidden;
    border: 1px solid #1f2937;
}

.ai-insight-box {
    background-color: #111827;
    border: 1px solid #1f2937;
    border-radius: 14px;
    padding: 18px;
    margin-bottom: 14px;
    line-height: 1.8;
}

</style>
""", unsafe_allow_html=True)


# ---------------- FINANCIAL HEALTH SCORE ----------------

def show_financial_health_score(df):

    st.markdown(
        "## 🏥 Financial Health Score"
    )

    score_data = calculate_financial_health_score(df)

    score = score_data["score"]

    status = score_data["status"]

    breakdown = score_data["breakdown"]

    if score >= 85:

        status_type = "success"

    elif score >= 70:

        status_type = "info"

    elif score >= 50:

        status_type = "warning"

    else:

        status_type = "error"

    col1, col2 = st.columns([1, 1])

    with col1:

        st.metric(
            "Financial Score",
            f"{score}/100"
        )

        st.progress(score)

        if status_type == "success":

            st.success(status)

        elif status_type == "info":

            st.info(status)

        elif status_type == "warning":

            st.warning(status)

        else:

            st.error(status)

        st.caption(
            "Calculated using savings rate, expense behavior, spending concentration, and budget discipline."
        )

    with col2:

        st.markdown(
            "### 📌 Score Breakdown"
        )

        if breakdown:

            for item in breakdown:

                st.write(f"• {item}")

        else:

            st.info(
                "No breakdown available."
            )


# ---------------- KPI CARDS ----------------

def show_summary_cards(df):

    totals = calculate_totals(df)

    total_income = totals["income"]

    total_expense = totals["expense"]

    savings = totals["savings"]

    top_category_data = category_breakdown(df)

    top_category = (
        top_category_data.index[0]
        if not top_category_data.empty
        else "N/A"
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "💰 Income",
            f"₹{total_income:,.0f}"
        )

    with col2:

        st.metric(
            "💸 Expenses",
            f"₹{total_expense:,.0f}"
        )

    with col3:

        st.metric(
            "💵 Savings",
            f"₹{savings:,.0f}"
        )

    with col4:

        st.metric(
            "🏷️ Top Category",
            top_category
        )


# ---------------- RULE INSIGHTS ----------------

def show_rule_based_insights(df):

    st.markdown(
        "## 🧠 Smart Insights"
    )

    insights = generate_rule_based_insights(df)

    if not insights:

        st.info(
            "Add more transactions to generate insights."
        )

        return

    for insight in insights:

        st.info(insight)


# ---------------- AI INSIGHTS ----------------

def show_ai_insights(df):

    st.markdown(
        "## 🤖 AI Financial Insights"
    )

    with st.spinner(
        "Analyzing spending patterns..."
    ):

        ai_output = generate_ai_insights(
            df.to_json()
        )

    ai_container = st.container(
        height=500
    )

    with ai_container:

        lines = ai_output.split("\n")

        for line in lines:

            if line.strip():

                st.markdown(
                    f"""
<div class="ai-insight-box">
{line.strip()}
</div>
""",
                    unsafe_allow_html=True
                )


# ---------------- BUDGET TRACKING ----------------

def show_budget_tracking(df):

    st.markdown(
        "## 💰 Monthly Budget Tracking"
    )

    st.caption(
        "Tracks only current month expenses."
    )

    budget_data = calculate_budget_usage(df)

    if not budget_data:

        st.info(
            "Set budgets to start tracking monthly spending."
        )

        return

    budget_container = st.container(
        height=500
    )

    with budget_container:

        for item in budget_data:

            used_percent = item["Used %"]

            if used_percent >= 100:

                progress_color = "🔴"

            elif used_percent >= 80:

                progress_color = "🟠"

            else:

                progress_color = "🟢"

            st.markdown(
                f"""
### {progress_color} {item['Category']}

- Monthly Budget: ₹{item['Budget']:.0f}
- Spent This Month: ₹{item['Spent']:.0f}
- Remaining: ₹{item['Remaining']:.0f}
- Used: {used_percent}%
"""
            )

            st.progress(
                min(int(used_percent), 100)
            )

            st.divider()


# ---------------- BUDGET ALERTS ----------------

def show_budget_alerts(df):

    alerts = generate_budget_alerts(df)

    if alerts:

        st.markdown(
            "## 🚨 Budget Alerts"
        )

        for alert in alerts:

            st.warning(alert)

        return True

    return False


# ---------------- RECENT TRANSACTIONS ----------------

def show_recent_transactions(df):

    st.markdown(
        "## 📋 Recent Transactions"
    )

    recent_df = (
        df.sort_values(
            by="Date",
            ascending=False
        )
        .head(10)
        .copy()
    )

    recent_df["Date"] = (
        recent_df["Date"]
        .dt.strftime("%Y-%m-%d")
    )

    st.dataframe(
        recent_df,
        use_container_width=True,
        hide_index=True
    )


# ---------------- PDF REPORT ----------------

def show_download_report(df):

    st.markdown(
        "## 📥 Download PDF Report"
    )

    st.info(
        "Download a complete financial report with charts, insights, and summaries."
    )

    if st.button(
        "📄 Generate PDF Report"
    ):

        with st.spinner(
            "Generating PDF report..."
        ):

            pdf_path = generate_financial_report(df)

            with open(pdf_path, "rb") as pdf_file:

                pdf_bytes = pdf_file.read()

            st.success(
                "PDF report generated successfully!"
            )

            st.download_button(
                label="⬇ Download PDF Report",
                data=pdf_bytes,
                file_name="financial_report.pdf",
                mime="application/pdf"
            )


# ---------------- MAIN DASHBOARD ----------------

def show_dashboard(df):

    st.title("📊 Financial Dashboard")

    if df.empty:

        st.info(
            "Add your first transaction to begin tracking your finances."
        )

        return

    # ---------------- MONTH FILTER ----------------

    available_months = get_available_months(df)

    selected_month = st.selectbox(
        "📅 Select Month",
        available_months
    )

    filtered_df = filter_by_month(
        df,
        selected_month
    )

    st.divider()

    # ---------------- KPI ----------------

    show_summary_cards(filtered_df)

    st.divider()

    # ---------------- HEALTH SCORE ----------------

    if selected_month == "Overall":

        show_financial_health_score(filtered_df)

        st.divider()

    # ---------------- CHARTS ----------------

    category_data = category_breakdown(filtered_df)

    monthly_data = monthly_trend(filtered_df)

    top_expense_df = top_expenses(filtered_df)

    col1, col2 = st.columns(2)

    with col1:

        show_category_chart(
            category_data
        )

    with col2:

        show_monthly_trend_chart(
            monthly_data
        )

    st.divider()

    show_top_expenses_chart(
        top_expense_df
    )

    st.divider()

    # ---------------- INSIGHTS ----------------

    show_rule_based_insights(filtered_df)

    st.divider()

    # ---------------- AI INSIGHTS ----------------

    show_ai_insights(filtered_df)

    st.divider()

    # ---------------- PDF ----------------

    show_download_report(filtered_df)

    st.divider()

    # ---------------- BUDGETS ----------------

    show_budget_tracking(filtered_df)

    has_alerts = show_budget_alerts(filtered_df)

    if has_alerts:

        st.divider()

    # ---------------- RECENT TRANSACTIONS ----------------

    show_recent_transactions(filtered_df)