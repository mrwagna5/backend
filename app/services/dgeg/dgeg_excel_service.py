from pathlib import Path
# config
from app.config import EXCEL_DIR, DGEG_FILE_PATH
# models
from app.domain.dgeg.models.indicators import DGEGIndicators
# services
from app.services.dgeg.excel import DGEGExcelMetrics

class DGEGExcelService:
    def __init__(
        self,
        base_dir: Path = EXCEL_DIR,
        filepath: str = DGEG_FILE_PATH,
    ):
        self.file_path = base_dir / filepath

    def calculate(self) -> DGEGIndicators:
        try:
            metrics = DGEGExcelMetrics(path = self.file_path)

            return DGEGIndicators(
                emissions_by_year = metrics.emissions_by_year(),
                avg_consumption_per_company = metrics.avg_consumption_by_company(),
                top_companies_highest_emissions = metrics.top_companies_by_emission(),
            )

        except FileNotFoundError:
            raise FileNotFoundError(f"Excel file not found at dir: {self.file_path}")
        except KeyError as e:
            raise KeyError(f"Missing required column in the Excel file: {e}")
        except Exception as e:
            raise RuntimeError(str(e))
