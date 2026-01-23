import pandas as pd
# config
from app.config import EXCEL_DIR
# models
from app.models.dgeg_indicators import IndicatorsDGEG
# utils
from app.utils.excel_handler import validate_excel, load_excel
# services/dgeg
from app.services.dgeg.excel.columns import REQUIRED_COLUMNS
from app.services.dgeg.excel.metrics import (
    calculate_emissions_by_year,
    calculate_avg_consumption,
    calculate_top_companies,
)

def calculate_dgeg_indicators() -> IndicatorsDGEG:
    file_path = EXCEL_DIR / "dgeg" / "Dados DGEG Challenge.xlsx" # TODO: parametrizar...

    try:
        df = load_excel(file_path)
        validate_excel(df, REQUIRED_COLUMNS)

        indicators = IndicatorsDGEG(
            emissions_by_year = calculate_emissions_by_year(df),
            avg_consumption_per_company = calculate_avg_consumption(df),
            top_companies_highest_emissions = calculate_top_companies(df),
        )

        return indicators

    except FileNotFoundError:
        raise FileNotFoundError(f"Excel file not found at dir: {EXCEL_DIR}")
    except KeyError as e:
        raise KeyError(f"Missing required column in the Excel file: {e}")
    except Exception as e:
        raise RuntimeError(f"{e}")
