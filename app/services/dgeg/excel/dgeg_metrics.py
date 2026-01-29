import pandas as pd
from typing import Optional
# utils
from app.utils.excel_handler import ExcelHandler
# domain
from app.domain.dgeg.models.indicators import (
    YearEmission,
    CompanyConsumption,
    TopCompanyEmission,
)
# services
from app.services.dgeg.excel.columns import (
    YEAR,
    COMPANY,
    ENERGY_CONSUMPTION,
    CO2_EMISSIONS,
)

from app.services.dgeg.excel import DGEGExcelValidator

class DGEGExcelMetrics:
    def __init__(
        self,
        path: Optional[str] = None,
        df: Optional[pd.DataFrame] = None,
    ):
        if df is not None:
            self.df = df
        elif path is not None:
            handler = ExcelHandler()
            self.df = handler.read(path)
        else:
            raise ValueError("Informe um path de ficheiro ou um DataFrame")

        self._validate()

    def _validate(self) -> None:
        validator = DGEGExcelValidator()
        validator.validate(self.df)

    """
    Total CO2 emissions by year
    """
    def emissions_by_year(self) -> list[YearEmission]:
        grouped = (
            self.df.groupby(YEAR)[CO2_EMISSIONS]
            .sum().round(2).items()
        )

        return [
            YearEmission(year=int(year), co2=float(co2))
            for year, co2 in grouped
        ]

    """
    Average energy consumption per company
    """
    def avg_consumption_by_company(self) -> list[CompanyConsumption]:
        grouped = (
            self.df.groupby(COMPANY)[ENERGY_CONSUMPTION]
            .mean().round(2).items()
        )

        return [
            CompanyConsumption(company=company, avg_consumption=float(avg))
            for company, avg in grouped
        ]

    """
    Top N companies with highest emissions
    """
    def top_companies_by_emission(self, top_n: int = 5) -> list[TopCompanyEmission]:
        grouped = (
            self.df.groupby(COMPANY)[CO2_EMISSIONS]
            .sum().round(2).sort_values(ascending=False).head(top_n).items()
        )

        return [
            TopCompanyEmission(company=company, co2_emissions=float(co2))
            for company, co2 in grouped
        ]
