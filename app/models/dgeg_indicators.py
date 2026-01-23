from pydantic import BaseModel

class YearEmission(BaseModel):
    year: int
    co2: float

class CompanyConsumption(BaseModel):
    company: str
    avg_consumption: float

class TopCompanyEmission(BaseModel):
    company: str
    co2_emissions: float

class IndicatorsDGEG(BaseModel):
    emissions_by_year: list[YearEmission]
    avg_consumption_per_company: list[CompanyConsumption]
    top_companies_highest_emissions: list[TopCompanyEmission]
