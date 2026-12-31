import os

from dotenv import load_dotenv

# Load environment variables before importing backend modules.
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.ml.classifier import predict_behaviour
from backend.app.schemas.contracts import APIResponse
from backend.app.r2.api.routes import router as r2_router


app = FastAPI(title="Adaptive Trap API", version="v1")

# Register R2 API routes.
app.include_router(r2_router)


# Configure CORS.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", response_model=APIResponse)
def health_check():
    return APIResponse(
        success=True,
        data={
            "status": "ok",
            "service": "adaptive-trap-api",
            "version": "v1",
        },
        error=None,
    )


@app.get("/api/v1/ml/status", response_model=APIResponse)
def ml_status():
    model_path = os.getenv("RF_MODEL_PATH")
    result = predict_behaviour(
        feature_rows=[{}],
        model_path=model_path,
    )

    return APIResponse(
        success=True,
        data=result,
        error=None,
    )
