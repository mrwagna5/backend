import pandas as pd
# config
from app.config import EXCEL_DIR
# models
from app.models.indicators import IndicatorsDGEG, YearEmission, CompanyConsumption, TopCompanyEmission
# utils
from app.utils.excel_columns import YEAR, COMPANY, ENERGY_CONSUMPTION, CO2_EMISSIONS
from app.utils.excel_validator import validate_excel

def load_excel(file_path: str) -> pd.DataFrame:
    try:
        df = pd.read_excel(file_path)
    except FileNotFoundError:
        raise FileNotFoundError(f"Excel file not found at path: {file_path}")
    except Exception as e:
        raise RuntimeError(f"Error reading Excel file at {file_path}: {e}")

    validate_excel(df) # Validate the structure and required columns

    if df.empty:
        raise ValueError(f"The Excel file at {file_path} is empty.")

    return df

def calculate_dgeg_indicators() -> IndicatorsDGEG:
    EXCEL_FILE_PATH = EXCEL_DIR / "Dados DGEG Challenge.xlsx"

    try:
        df = load_excel(str(EXCEL_FILE_PATH))

        indicators = IndicatorsDGEG(
            emissions_by_year=[],
            avg_consumption_per_company=[],
            top_companies_highest_emissions=[],
        )

        # Total CO2 emissions by year
        indicators.emissions_by_year = [
            YearEmission(year=int(k), co2=float(v))
            for k, v in df.groupby(YEAR)[CO2_EMISSIONS].sum().round(2).items()
        ]

        # Average energy consumption per company
        indicators.avg_consumption_per_company = [
            CompanyConsumption(company=k, avg_consumption=float(v))
            for k, v in df.groupby(COMPANY)[ENERGY_CONSUMPTION].mean().round(2).items()
        ]

        # Top N companies with highest emissions
        indicators.top_companies_highest_emissions = [
            TopCompanyEmission(company=k, co2_emissions=float(v))
            for k, v in df.groupby(COMPANY)[CO2_EMISSIONS].sum().round(2)
                .sort_values(ascending=False)
                .head(5)
                .items()
        ]

        return indicators

    except FileNotFoundError:
        raise FileNotFoundError(f"Excel file not found at dir: {EXCEL_DIR}")
    except KeyError as e:
        raise KeyError(f"Missing required column in the Excel file: {e}")
    except Exception as e:
        raise RuntimeError(f"{e}")
