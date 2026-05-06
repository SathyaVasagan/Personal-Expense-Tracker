import streamlit as st


def show_filters(df, key_prefix=""):

    categories = ["All"] + sorted(
        df["Category"]
        .dropna()
        .unique()
        .tolist()
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        selected_category = st.selectbox(
            "Category",
            categories,
            key=f"{key_prefix}_category"
        )

    with col2:

        start_date = st.date_input(
            "Start Date",
            value=df["Date"].min(),
            key=f"{key_prefix}_start"
        )

    with col3:

        end_date = st.date_input(
            "End Date",
            value=df["Date"].max(),
            key=f"{key_prefix}_end"
        )

    return {
        "category": selected_category,
        "start_date": start_date,
        "end_date": end_date
    }