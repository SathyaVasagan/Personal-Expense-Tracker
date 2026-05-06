import plotly.express as px
import streamlit as st


# ---------------- DASHBOARD STYLE ----------------

def apply_dashboard_style(fig):

    fig.update_layout(

        template="plotly_dark",

        height=420,

        margin=dict(
            l=30,
            r=30,
            t=60,
            b=30
        ),

        paper_bgcolor="#0e1117",
        plot_bgcolor="#0e1117",

        font=dict(
            size=14
        ),

        title=dict(
            x=0.02,
            font=dict(size=20)
        )
    )

    return fig


# ---------------- PDF STYLE ----------------

def apply_pdf_style(fig):

    fig.update_layout(

        template="plotly_white",

        height=380,

        margin=dict(
            l=40,
            r=40,
            t=60,
            b=40
        ),

        paper_bgcolor="white",
        plot_bgcolor="white",

        font=dict(
            size=12,
            color="black"
        ),

        title=dict(
            x=0.02,
            font=dict(
                size=18,
                color="black"
            )
        )
    )

    return fig


# ---------------- CATEGORY CHART ----------------

def get_category_chart(
    category_data,
    for_pdf=False
):

    fig = px.pie(
        values=category_data.values,
        names=category_data.index,
        hole=0.45
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    fig.update_layout(
        title="Category Breakdown",
        showlegend=False
    )

    if for_pdf:
        return apply_pdf_style(fig)

    return apply_dashboard_style(fig)


# ---------------- MONTHLY TREND ----------------

def get_monthly_trend_chart(
    monthly_data,
    for_pdf=False
):

    fig = px.line(
        monthly_data,
        x="Month",
        y="Amount",
        markers=True
    )

    fig.update_traces(
        line=dict(width=3),
        marker=dict(size=8)
    )

    fig.update_layout(
        title="Monthly Spending Trend",
        xaxis_title="Month",
        yaxis_title="Amount"
    )

    if for_pdf:
        return apply_pdf_style(fig)

    return apply_dashboard_style(fig)


# ---------------- TOP EXPENSES ----------------

def get_top_expenses_chart(
    top_expense_df,
    for_pdf=False
):

    fig = px.bar(
        top_expense_df,
        x="Description",
        y="Amount"
    )

    fig.update_layout(
        title="Top Expenses",
        xaxis_title="Description",
        yaxis_title="Amount"
    )

    if for_pdf:
        return apply_pdf_style(fig)

    return apply_dashboard_style(fig)


# ---------------- DISPLAY FUNCTIONS ----------------

def show_category_chart(category_data):

    st.subheader("📊 Category Breakdown")

    if category_data.empty:

        st.info(
            "No expense data available."
        )

        return

    fig = get_category_chart(category_data)

    st.plotly_chart(
        fig,
        use_container_width=True
    )


def show_monthly_trend_chart(monthly_data):

    st.subheader("📈 Monthly Spending Trend")

    if monthly_data.empty:

        st.info(
            "No monthly data available."
        )

        return

    fig = get_monthly_trend_chart(monthly_data)

    st.plotly_chart(
        fig,
        use_container_width=True
    )


def show_top_expenses_chart(top_expense_df):

    st.subheader("💸 Top Expenses")

    if top_expense_df.empty:

        st.info(
            "No expense data available."
        )

        return

    fig = get_top_expenses_chart(top_expense_df)

    st.plotly_chart(
        fig,
        use_container_width=True
    )