import pandas as pd
from typing import Set

from app.services.dgeg.excel.columns import (
  YEAR, COMPANY, SECTOR, ENERGY_CONSUMPTION, CO2_EMISSIONS
)

class DGEGExcelValidator:
    REQUIRED_COLUMNS: Set[str] = {
        YEAR, COMPANY,
        ENERGY_CONSUMPTION,
        CO2_EMISSIONS,
    }

    def validate(self, df: pd.DataFrame) -> None:
        missing: Set[str] = self.REQUIRED_COLUMNS - set(df.columns)
        if missing:
          raise ValueError(f"Colunas obrigatórias ausentes: {', '.join(sorted(missing))}")
