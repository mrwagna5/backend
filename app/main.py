import uvicorn
from fastapi import FastAPI, HTTPException, status
import logging
# middleware
from app.core.middleware.cors import setup_cors
# models
from app.models.api_response import HttpResponse
from app.models.dgeg_indicators import IndicatorsDGEG
# services
from app.services.dgeg.dgeg_excel_service import calculate_dgeg_indicators

app = FastAPI()

setup_cors(app)

logger = logging.getLogger(__name__)

@app.get(
    "/indicators",
    tags=["DGEG"],
    response_model=HttpResponse[IndicatorsDGEG],
    status_code=status.HTTP_200_OK,
    summary="Obter indicadores DGEG",
    description="Calcula e retorna os indicadores DGEG"
)
def get_indicators() -> HttpResponse[IndicatorsDGEG]:
    try:
        indicators = calculate_dgeg_indicators()

        return HttpResponse(
            status_code=status.HTTP_200_OK,
            data=indicators,
            message="Success",
            success=True
        )

    except Exception as e:
        logger.exception("Erro inesperado ao calcular indicadores DGEG")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
