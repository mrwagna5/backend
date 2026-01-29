import pandas as pd
from pathlib import Path

class ExcelHandler:

    def __init__(self, engine: str = "openpyxl"):
        self.engine = engine

    def read(self, file_path: str | Path, sheet_name: int | str = 0) -> pd.DataFrame:
        try:
            df = pd.read_excel(str(file_path), engine=self.engine, sheet_name=sheet_name)

        except FileNotFoundError:
            raise FileNotFoundError(f"Excel file not found at path: {file_path}")

        except Exception as e:
            raise RuntimeError(f"Error reading Excel file at {file_path}: {e}")

        if df.empty:
            raise ValueError(f"The Excel file at {file_path} is empty.")

        return df
