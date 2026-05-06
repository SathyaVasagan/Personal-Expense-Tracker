import streamlit as st

from dotenv import load_dotenv

load_dotenv()

from modules.data_handler import load_data
from modules.analyzer import filter_data

from ui.input_form import (
    show_input_form,
    show_csv_upload
)

from ui.dashboard import show_dashboard
from ui.filters import show_filters
from ui.budget_ui import show_budget_ui
from ui.transactions import show_transactions


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Expense Analyzer",
    layout="wide"
)

st.title("💸 Expense Analyzer")


# ---------------- LOAD DATA ----------------

df = load_data()


# ---------------- TABS ----------------

tab1, tab2, tab3, tab4, tab5 = st.tabs([

    "📊 Dashboard",
    "➕ Manual Entry",
    "📂 CSV Upload",
    "💰 Budgets",
    "📋 Transactions"

])


# ---------------- DASHBOARD TAB ----------------

with tab1:

    show_dashboard(df)


# ---------------- MANUAL ENTRY ----------------

with tab2:

    show_input_form()


# ---------------- CSV UPLOAD ----------------

with tab3:

    show_csv_upload()


# ---------------- BUDGETS ----------------

with tab4:

    show_budget_ui()


# ---------------- TRANSACTIONS ----------------

with tab5:

    if not df.empty:

        st.markdown("## 🔍 Transaction Filters")

        transaction_filters = show_filters(
            df,
            key_prefix="transactions"
        )

        transaction_df = filter_data(
            df=df,
            selected_category=transaction_filters["category"],
            start_date=transaction_filters["start_date"],
            end_date=transaction_filters["end_date"]
        )

    else:

        transaction_df = df

    show_transactions(transaction_df)