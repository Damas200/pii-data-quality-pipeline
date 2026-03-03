import pandas as pd
from pathlib import Path


def load_csv(path: str) -> pd.DataFrame:
    """
    Load CSV file into pandas DataFrame.

    Args:
        path (str): Path to raw CSV file.

    Returns:
        pd.DataFrame: Loaded dataset.
    """
    file_path = Path(path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    df = pd.read_csv(file_path)
    return df