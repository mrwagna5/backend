import pandas as pd
from typing import Set

"""
Validate excel structure
"""
def validate_excel(df: pd.DataFrame, required_columns: set):
    missing: Set[str] = required_columns - set(df.columns)
    if missing:
        raise ValueError(f"Colunas obrigatórias ausentes: {', '.join(sorted(missing))}")

"""
Load excel file
"""
def load_excel(file_path: str) -> pd.DataFrame:
    try:
        df = pd.read_excel(str(file_path), engine="openpyxl")

    except FileNotFoundError:
        raise FileNotFoundError(f"Excel file not found at path: {file_path}")
    except Exception as e:
        raise RuntimeError(f"Error reading Excel file at {file_path}: {e}")

    if df.empty:
        raise ValueError(f"The Excel file at {file_path} is empty.")

    return df