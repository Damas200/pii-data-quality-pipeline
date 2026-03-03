import re
import pandas as pd


def mask_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Apply PII masking to sensitive columns.

    Args:
        df (pd.DataFrame): Clean dataset.

    Returns:
        pd.DataFrame: Masked dataset.
    """
    masked = df.copy()

    # Mask email (preserve first character + domain)
    masked["email"] = masked["email"].apply(
        lambda x: re.sub(r"(^.).*(@.*$)", r"\1***\2", str(x))
    )

    # Mask phone (preserve last 4 digits)
    masked["phone"] = masked["phone"].apply(
        lambda x: f"***-***-{str(x)[-4:]}"
    )

    # Fully mask address
    masked["address"] = "***MASKED***"

    return masked