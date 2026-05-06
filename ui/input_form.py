import streamlit as st
import pandas as pd

from modules.data_handler import (
    add_transaction,
    clean_uploaded_data,
    append_uploaded_data
)

from modules.categorizer import (
    detect_category
)


CATEGORIES = [
    "Auto",
    "Food",
    "Travel",
    "Shopping",
    "Bills",
    "Entertainment",
    "Salary",
    "Health",
    "Other"
]


# ---------------- MANUAL ENTRY ----------------

def show_input_form():

    st.subheader("➕ Add Transaction")

    with st.form(
        "expense_form",
        clear_on_submit=True
    ):

        amount = st.number_input(
            "Amount",
            min_value=0.0,
            step=1.0
        )

        category = st.selectbox(
            "Category",
            CATEGORIES
        )

        txn_type = st.selectbox(
            "Type",
            ["Expense", "Income"]
        )

        date = st.date_input(
            "Date"
        )

        description = st.text_input(
            "Description (Optional)"
        )

        submitted = st.form_submit_button(
            "Add Transaction"
        )

        if submitted:

            if amount <= 0:

                st.error(
                    "Amount must be greater than 0."
                )

            else:

                final_category = category

                if category == "Auto":

                    final_category = detect_category(
                        description
                    )

                add_transaction(
                    date=date,
                    amount=amount,
                    category=final_category,
                    description=description,
                    txn_type=txn_type
                )

                st.success(
                    "Transaction added successfully!"
                )

                st.rerun()


# ---------------- CSV UPLOAD ----------------

def show_csv_upload():

    st.subheader("📂 Upload CSV")

    uploaded_file = st.file_uploader(
        "Upload expense CSV file",
        type=["csv"]
    )

    st.markdown("""
### Supported CSV Columns

Required:
- Date
- Amount
- Type

Optional:
- Category
- Description

Supported alternative column names:
- Transaction Date
- Debit / Credit
- Remarks / Note
""")

    if uploaded_file is not None:

        try:

            uploaded_df = pd.read_csv(
                uploaded_file
            )

            cleaning_result = (
                clean_uploaded_data(
                    uploaded_df
                )
            )

            cleaned_df = (
                cleaning_result["cleaned_df"]
            )

            upload_result = (
                append_uploaded_data(
                    cleaned_df
                )
            )

            st.success(
                "CSV uploaded successfully!"
            )

            # ---------------- SUMMARY ----------------

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Added Rows",
                    upload_result["added_rows"]
                )

            with col2:

                st.metric(
                    "Duplicates Skipped",
                    upload_result["duplicate_rows"]
                )

            with col3:

                st.metric(
                    "Invalid Rows Removed",
                    cleaning_result["removed_rows"]
                )

            st.divider()

            st.subheader(
                "📋 Cleaned Transactions"
            )

            preview_df = cleaned_df.copy()

            preview_df["Date"] = (
                preview_df["Date"]
                .dt.strftime("%Y-%m-%d")
            )

            st.dataframe(
                preview_df,
                use_container_width=True,
                hide_index=True
            )

        except Exception as e:

            st.error(
                f"Upload failed: {e}"
            )