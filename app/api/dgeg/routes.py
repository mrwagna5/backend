import logging
from fastapi import APIRouter, HTTPException, status
# models
from app.shared.models.api.api_response import HttpResponse
from app.domain.dgeg.models.indicators import DGEGIndicators
# services/dgeg
from app.services.dgeg.dgeg_excel_service import DGEGExcelService

logger = logging.getLogger(__name__)

router = APIRouter(prefix="", tags=["DGEG"])

@router.get(
    "/indicators",
    response_model = HttpResponse[DGEGIndicators],
    status_code = status.HTTP_200_OK,
    summary = "Obter indicadores DGEG",
    description = "Calcula e retorna os indicadores DGEG",
)
def get_indicators() -> HttpResponse[DGEGIndicators]:
    try:
      service = DGEGExcelService()

      indicators = service.calculate()

      return HttpResponse(
         status_code = status.HTTP_200_OK,
         data = indicators,
         message = "Success",
         success = True,
      )

    except Exception as e:
      logger.exception("Erro inesperado ao calcular indicadores DGEG")
      raise HTTPException(
         status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
         detail = str(e),
      )
