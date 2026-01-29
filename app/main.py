from fastapi import FastAPI
# core
from app.core.middleware.cors import setup_cors
# api
from app.api.dgeg.routes import router as dgeg_router

app = FastAPI()

setup_cors(app)

app.include_router(dgeg_router)
