import streamlit as st

from modules.budget import (
    set_budget,
    load_budgets,
    delete_budget
)


CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Bills",
    "Entertainment",
    "Health",
    "Other"
]


def show_budget_ui():

    st.subheader("💰 Monthly Budget Management")

    st.info(
        "Budgets are tracked monthly and apply only to expense categories."
    )

    # ---------------- ADD / UPDATE ----------------

    with st.form("budget_form"):

        category = st.selectbox(
            "Category",
            CATEGORIES
        )

        amount = st.number_input(
            "Monthly Budget",
            min_value=0.0,
            step=100.0
        )

        submitted = st.form_submit_button(
            "Save / Update Budget"
        )

        if submitted:

            set_budget(
                category,
                amount
            )

            st.success(
                f"{category} monthly budget saved successfully!"
            )

            st.rerun()

    st.divider()

    # ---------------- CURRENT BUDGETS ----------------

    st.subheader("📋 Current Monthly Budgets")

    budgets = load_budgets()

    if not budgets:

        st.info(
            "No budgets set."
        )

        return

    # ---------------- SCROLLABLE BUDGET SECTION ----------------

    budget_container = st.container(
        height=500
    )

    with budget_container:

        for category, amount in budgets.items():

            with st.container():

                col1, col2, col3 = st.columns([4, 2, 2])

                with col1:

                    st.markdown(
                        f"### {category}"
                    )

                    st.write(
                        f"Monthly Limit: ₹{amount:,.0f}"
                    )

                with col2:

                    edit_amount = st.number_input(
                        f"Edit {category}",
                        min_value=0.0,
                        value=float(amount),
                        step=100.0,
                        key=f"edit_{category}"
                    )

                    if st.button(
                        f"💾 Update",
                        key=f"update_{category}"
                    ):

                        set_budget(
                            category,
                            edit_amount
                        )

                        st.success(
                            f"{category} budget updated!"
                        )

                        st.rerun()

                with col3:

                    st.write("")
                    st.write("")

                    if st.button(
                        f"🗑 Delete",
                        key=f"delete_{category}"
                    ):

                        delete_budget(category)

                        st.success(
                            f"{category} budget deleted!"
                        )

                        st.rerun()

                st.divider()