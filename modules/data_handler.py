import pandas as pd
import os

from modules.categorizer import (
    detect_category,
    clean_description
)


DATA_FILE = "data/user_data.csv"

REQUIRED_COLUMNS = [
    "Date",
    "Amount",
    "Category",
    "Description",
    "Type"
]

COLUMN_MAPPINGS = {

    "transaction date": "Date",
    "date": "Date",

    "amount": "Amount",
    "debit": "Amount",
    "credit": "Amount",

    "category": "Category",

    "description": "Description",
    "remarks": "Description",
    "note": "Description",

    "type": "Type"
}


def initialize_data_file():

    if not os.path.exists("data"):
        os.makedirs("data")

    if not os.path.exists(DATA_FILE):

        df = pd.DataFrame(
            columns=REQUIRED_COLUMNS
        )

        df.to_csv(
            DATA_FILE,
            index=False
        )


def load_data():

    initialize_data_file()

    df = pd.read_csv(DATA_FILE)

    if not df.empty:

        df["Date"] = pd.to_datetime(
            df["Date"]
        )

    return df


def save_data(df):

    df.to_csv(
        DATA_FILE,
        index=False
    )


def add_transaction(
    date,
    amount,
    category,
    description,
    txn_type
):

    df = load_data()

    description = clean_description(
        description
    )

    if not category or category == "Auto":

        category = detect_category(
            description
        )

    new_row = {
        "Date": pd.to_datetime(date),
        "Amount": float(amount),
        "Category": category,
        "Description": description,
        "Type": txn_type
    }

    df = pd.concat(
        [df, pd.DataFrame([new_row])],
        ignore_index=True
    )

    save_data(df)


def delete_transaction(index):

    df = load_data()

    if index in df.index:

        df = df.drop(index)

    save_data(df)


def update_transaction(
    index,
    updated_row
):

    df = load_data()

    if index not in df.index:
        return

    for key, value in updated_row.items():

        if key == "Date":
            value = pd.to_datetime(value)

        df.at[index, key] = value

    save_data(df)


def reset_all_transactions():

    empty_df = pd.DataFrame(
        columns=REQUIRED_COLUMNS
    )

    save_data(empty_df)


# ---------------- COLUMN NORMALIZATION ----------------

def normalize_columns(df):

    cleaned_columns = {}

    for col in df.columns:

        normalized = (
            str(col)
            .strip()
            .lower()
        )

        if normalized in COLUMN_MAPPINGS:

            cleaned_columns[col] = (
                COLUMN_MAPPINGS[normalized]
            )

    df = df.rename(
        columns=cleaned_columns
    )

    return df


# ---------------- DUPLICATE REMOVAL ----------------

def remove_duplicates(
    uploaded_df,
    existing_df
):

    if existing_df.empty:
        return uploaded_df, 0

    existing_df = existing_df.copy()

    existing_df["unique_key"] = (
        existing_df["Date"].astype(str)
        + existing_df["Amount"].astype(str)
        + existing_df["Description"].astype(str)
    )

    uploaded_df["unique_key"] = (
        uploaded_df["Date"].astype(str)
        + uploaded_df["Amount"].astype(str)
        + uploaded_df["Description"].astype(str)
    )

    before_count = len(uploaded_df)

    uploaded_df = uploaded_df[
        ~uploaded_df["unique_key"].isin(
            existing_df["unique_key"]
        )
    ]

    removed_count = (
        before_count - len(uploaded_df)
    )

    uploaded_df = uploaded_df.drop(
        columns=["unique_key"]
    )

    return uploaded_df, removed_count


# ---------------- CSV CLEANING ----------------

def clean_uploaded_data(df):

    original_count = len(df)

    # Normalize column names
    df = normalize_columns(df)

    missing_columns = [

        col for col in REQUIRED_COLUMNS

        if col not in df.columns
    ]

    if missing_columns:

        raise ValueError(
            f"Missing columns: {', '.join(missing_columns)}"
        )

    df = df[REQUIRED_COLUMNS]

    # Remove empty rows
    df = df.dropna(how="all")

    # Clean descriptions
    df["Description"] = (
        df["Description"]
        .fillna("")
        .apply(clean_description)
    )

    # Convert dates safely
    df["Date"] = pd.to_datetime(
        df["Date"],
        errors="coerce"
    )

    # Remove invalid dates
    invalid_dates = (
        df["Date"].isna().sum()
    )

    df = df.dropna(
        subset=["Date"]
    )

    # Clean amount
    df["Amount"] = (
        df["Amount"]
        .astype(str)
        .str.replace("₹", "")
        .str.replace("Rs.", "")
        .str.replace(",", "")
        .str.strip()
    )

    df["Amount"] = pd.to_numeric(
        df["Amount"],
        errors="coerce"
    )

    invalid_amounts = (
        df["Amount"].isna().sum()
    )

    df = df.dropna(
        subset=["Amount"]
    )

    # Remove negative/zero values
    df = df[
        df["Amount"] > 0
    ]

    # Normalize type
    df["Type"] = (
        df["Type"]
        .astype(str)
        .str.strip()
        .str.title()
    )

    df["Type"] = df["Type"].replace({

        "Debit": "Expense",
        "Credit": "Income",
        "Spent": "Expense"
    })

    valid_types = [
        "Expense",
        "Income"
    ]

    df = df[
        df["Type"].isin(valid_types)
    ]

    # Auto category detection
    df["Category"] = df.apply(

        lambda row:

        detect_category(
            row["Description"]
        )

        if (
            pd.isna(row["Category"])
            or row["Category"] == ""
            or row["Category"] == "Auto"
        )

        else row["Category"],

        axis=1
    )

    removed_rows = (
        original_count - len(df)
    )

    return {
        "cleaned_df": df,
        "removed_rows": removed_rows,
        "invalid_dates": invalid_dates,
        "invalid_amounts": invalid_amounts
    }


# ---------------- SAVE UPLOADED DATA ----------------

def append_uploaded_data(uploaded_df):

    existing_df = load_data()

    uploaded_df, duplicate_count = (
        remove_duplicates(
            uploaded_df,
            existing_df
        )
    )

    combined_df = pd.concat(
        [existing_df, uploaded_df],
        ignore_index=True
    )

    save_data(combined_df)

    return {
        "added_rows": len(uploaded_df),
        "duplicate_rows": duplicate_count
    }