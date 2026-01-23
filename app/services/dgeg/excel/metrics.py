import pandas as pd
# models
from app.models.dgeg_indicators import YearEmission, CompanyConsumption, TopCompanyEmission
# services/dgeg
from app.services.dgeg.excel.columns import YEAR, COMPANY, ENERGY_CONSUMPTION, CO2_EMISSIONS

"""
Total CO2 emissions by year
"""
def calculate_emissions_by_year(df: pd.DataFrame) -> list[YearEmission]:
    grouped = df.groupby(YEAR)[CO2_EMISSIONS].sum().round(2).items()
    return [YearEmission(year=int(k), co2=float(v)) for k, v in grouped]

"""
Average energy consumption per company
"""
def calculate_avg_consumption(df: pd.DataFrame) -> list[CompanyConsumption]:
    grouped = df.groupby(COMPANY)[ENERGY_CONSUMPTION].mean().round(2).items()
    return [CompanyConsumption(company=k, avg_consumption=float(v)) for k, v in grouped]

"""
Top N companies with highest emissions
"""
def calculate_top_companies(df: pd.DataFrame, top_n: int = 5) -> list[TopCompanyEmission]:
    grouped = df.groupby(COMPANY)[CO2_EMISSIONS].sum().round(2).sort_values(ascending=False).head(top_n).items()
    return [TopCompanyEmission(company=k, co2_emissions=float(v)) for k, v in grouped]
