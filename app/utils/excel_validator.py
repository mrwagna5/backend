import pandas as pd
from typing import Set
# utils
from app.utils.excel_columns import REQUIRED_COLUMNS

def validate_excel(df: pd.DataFrame):
    missing: Set[str] = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Colunas obrigatórias ausentes: {', '.join(sorted(missing))}")
