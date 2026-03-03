import pandas as pd


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and standardize customer dataset.

    Args:
        df (pd.DataFrame): Raw dataset.

    Returns:
        pd.DataFrame: Cleaned dataset.
    """
    df = df.copy()

    # Names
    # --------------------------
    df["first_name"] = df["first_name"].fillna("Unknown").str.strip().str.title()
    df["last_name"] = df["last_name"].fillna("Unknown").str.strip().str.title()

    # Email
    # --------------------------
    df["email"] = df["email"].str.strip().str.lower()

    # Phone normalization
    # --------------------------
    df["phone"] = df["phone"].str.replace(r"\D", "", regex=True)
    df["phone"] = df["phone"].apply(
        lambda x: f"{x[:3]}-{x[3:6]}-{x[6:10]}" if len(x) == 10 else "000-000-0000"
    )

    # Dates
    # --------------------------
    df["date_of_birth"] = (
        pd.to_datetime(df["date_of_birth"], errors="coerce")
        .fillna(pd.Timestamp("1900-01-01"))
    )

    df["created_date"] = (
        pd.to_datetime(df["created_date"], errors="coerce")
        .fillna(pd.Timestamp("2024-01-01"))
    )

    # Address
    # --------------------------
    df["address"] = df["address"].fillna("Unknown Address").str.strip()

    df.loc[df["address"].str.len() < 10, "address"] = "Unknown Address"

    # Income
    # --------------------------
    df["income"] = pd.to_numeric(df["income"], errors="coerce").fillna(0)

    # Account Status
    # --------------------------
    df["account_status"] = (
        df["account_status"].fillna("inactive").str.strip().str.lower()
    )

    return df