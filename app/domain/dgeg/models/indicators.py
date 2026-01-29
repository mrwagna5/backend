from dataclasses import dataclass

@dataclass
class YearEmission:
    year: int
    co2: float

@dataclass
class CompanyConsumption:
    company: str
    avg_consumption: float

@dataclass
class TopCompanyEmission:
    company: str
    co2_emissions: float

@dataclass
class DGEGIndicators:
    emissions_by_year: list[YearEmission]
    avg_consumption_per_company: list[CompanyConsumption]
    top_companies_highest_emissions: list[TopCompanyEmission]
