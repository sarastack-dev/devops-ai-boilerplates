from __future__ import annotations

import hmac
import os
import time
from contextlib import asynccontextmanager
from typing import Any

from fastapi import Depends, FastAPI, Header, HTTPException, status
from pydantic import BaseModel, Field

APP_START_TIME = time.monotonic()
MODEL_NAME = os.getenv("MODEL_NAME", "demo-classifier-v1")


class ModelService:
    """Placeholder wrapper where Colab inference code plugs in.

    Replace `load()` and `predict()` with torch, transformers,
    onnxruntime, scikit-learn, or joblib logic as needed.
    """

    def __init__(self, model_name: str) -> None:
        self.model_name = model_name
        self.loaded = False

    def load(self) -> None:
        # Example: self.model = joblib.load("weights/model.pkl")
        self.loaded = True

    def predict(self, text: str) -> tuple[str, float, dict[str, Any]]:
        positive_terms = ("great", "fast", "clean", "good", "love", "ready", "awesome")
        negative_terms = ("bad", "slow", "error", "broken", "fail", "issue", "crash")
        lowered = text.lower()
        pos_hits = sum(term in lowered for term in positive_terms)
        neg_hits = sum(term in lowered for term in negative_terms)

        if pos_hits > neg_hits:
            label, score = "positive", 0.85
        elif neg_hits > pos_hits:
            label, score = "negative", 0.85
        else:
            label, score = "neutral", 0.50

        meta = {
            "char_count": len(text),
            "word_count": len(text.split()),
            "demo_mode": True,
        }
        return label, score, meta


model_service = ModelService(MODEL_NAME)


@asynccontextmanager
async def lifespan(_: FastAPI):
    model_service.load()
    yield


app = FastAPI(
    title="AI Model API Wrapper",
    version="1.0.0",
    description="Dockerized FastAPI template for turning Colab notebooks and ML scripts into REST APIs.",
    lifespan=lifespan,
)


def verify_api_key(
    x_api_key: str | None = Header(default=None, alias="X-API-Key"),
) -> None:
    expected = os.getenv("API_KEY", "").strip()
    if not expected:
        return
    if not x_api_key or not hmac.compare_digest(x_api_key, expected):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing X-API-Key header.",
        )


class PredictRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        max_length=10000,
        examples=["FastAPI with Docker makes deploying AI scripts clean and fast."],
    )


class PredictResponse(BaseModel):
    model: str
    label: str
    score: float
    latency_ms: float
    meta: dict[str, Any]


class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
    model_name: str
    uptime_sec: float


@app.get("/health", response_model=HealthResponse, tags=["System"])
def health_check() -> HealthResponse:
    return HealthResponse(
        status="ok" if model_service.loaded else "loading",
        model_loaded=model_service.loaded,
        model_name=model_service.model_name,
        uptime_sec=round(time.monotonic() - APP_START_TIME, 2),
    )


@app.post(
    "/v1/predict",
    response_model=PredictResponse,
    dependencies=[Depends(verify_api_key)],
    tags=["Inference"],
)
def predict(payload: PredictRequest) -> PredictResponse:
    if not model_service.loaded:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model is not loaded yet.",
        )

    started = time.perf_counter()
    label, score, meta = model_service.predict(payload.text)
    latency_ms = round((time.perf_counter() - started) * 1000, 3)

    return PredictResponse(
        model=model_service.model_name,
        label=label,
        score=score,
        latency_ms=latency_ms,
        meta=meta,
    )
