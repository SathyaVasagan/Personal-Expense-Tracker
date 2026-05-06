import streamlit as st

from modules.data_handler import (
    delete_transaction,
    update_transaction,
    reset_all_transactions
)

from modules.categorizer import (
    detect_category
)


CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Bills",
    "Entertainment",
    "Health",
    "Salary",
    "Other"
]


def show_transactions(df):

    st.subheader("📋 Manage Transactions")

    if df.empty:

        st.info("No transactions available.")
        return

    # ---------------- DOWNLOAD CSV ----------------

    from datetime import datetime

    current_date = datetime.now().strftime("%Y-%m-%d")

    csv_data = df.to_csv(index=False)

    file_name = (
        f"expense_transactions_{current_date}.csv"
    )

    st.download_button(
        label="📥 Download Transactions CSV",
        data=csv_data,
        file_name=file_name,
        mime="text/csv"
    )

    st.divider()

    # ---------------- SCROLLABLE TRANSACTION SECTION ----------------

    transaction_container = st.container(
        height=500
    )

    with transaction_container:

        display_df = (
            df.sort_values(
                by="Date",
                ascending=False
            )
            .reset_index()
        )

        for _, row in display_df.iterrows():

            transaction_id = row["index"]

            with st.expander(

                f"{row['Date'].date()} | ₹{row['Amount']} | {row['Category']}"

            ):

                st.write(
                    f"**Description:** {row['Description']}"
                )

                st.write(
                    f"**Type:** {row['Type']}"
                )

                st.divider()

                # ---------------- EDIT FORM ----------------

                st.markdown("### ✏️ Edit Transaction")

                with st.form(f"edit_form_{transaction_id}"):

                    updated_amount = st.number_input(
                        "Amount",
                        min_value=0.0,
                        value=float(row["Amount"]),
                        step=1.0
                    )

                    updated_category = st.selectbox(
                        "Category",
                        options=["Auto"] + CATEGORIES,
                        index=(
                            CATEGORIES.index(row["Category"]) + 1
                            if row["Category"] in CATEGORIES
                            else 0
                        )
                    )

                    updated_type = st.selectbox(
                        "Type",
                        options=["Expense", "Income"],
                        index=(
                            0
                            if row["Type"] == "Expense"
                            else 1
                        )
                    )

                    updated_date = st.date_input(
                        "Date",
                        value=row["Date"]
                    )

                    updated_description = st.text_input(
                        "Description",
                        value=row["Description"]
                    )

                    save_button = st.form_submit_button(
                        "💾 Save Changes"
                    )

                    if save_button:

                        final_category = updated_category

                        if updated_category == "Auto":

                            final_category = detect_category(
                                updated_description
                            )

                        updated_row = {

                            "Amount": updated_amount,
                            "Category": final_category,
                            "Type": updated_type,
                            "Date": updated_date,
                            "Description": updated_description
                        }

                        update_transaction(
                            transaction_id,
                            updated_row
                        )

                        st.success(
                            "Transaction updated successfully!"
                        )

                        st.rerun()

                st.divider()

                # ---------------- DELETE ----------------

                delete_button = st.button(
                    f"🗑️ Delete Transaction {transaction_id}"
                )

                if delete_button:

                    delete_transaction(
                        transaction_id
                    )

                    st.success(
                        "Transaction deleted successfully!"
                    )

                    st.rerun()

    st.divider()

    # ---------------- RESET ALL ----------------

    st.subheader("⚠️ Danger Zone")

    confirm_reset = st.checkbox(
        "I understand this will permanently delete all transactions."
    )

    if st.button("🗑️ Reset All Transactions"):

        if confirm_reset:

            reset_all_transactions()

            st.success(
                "All transactions deleted successfully!"
            )

            st.rerun()

        else:

            st.error(
                "Please confirm before resetting."
            )

    st.divider()