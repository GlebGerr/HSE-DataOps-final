import logging
import time

from fastapi import FastAPI
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from starlette.responses import Response

from app.db import SessionLocal, PredictionLog, init_db
from app.logging_config import setup_logging
from app.model import predict
from app.schemas import PredictRequest, PredictResponse


setup_logging()
logger = logging.getLogger(__name__)

app = FastAPI(title="ML Service", version="1.0.0")

REQUEST_COUNT = Counter(
    "ml_service_requests_total",
    "Total number of prediction requests"
)

REQUEST_LATENCY = Histogram(
    "ml_service_request_latency_seconds",
    "Latency of prediction requests"
)


@app.on_event("startup")
def startup_event():
    init_db()
    logger.info("ML service started")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/v1/predict", response_model=PredictResponse)
def predict_endpoint(payload: PredictRequest):
    start = time.perf_counter()
    REQUEST_COUNT.inc()

    prediction, inference_time_ms, model_version = predict(payload.features)

    if SessionLocal:
        db = SessionLocal()
        try:
            row = PredictionLog(
                input_data={"features": payload.features},
                prediction=prediction,
                inference_time_ms=inference_time_ms,
                model_version=model_version,
            )
            db.add(row)
            db.commit()
        finally:
            db.close()

    logger.info(
        f"prediction_request input={payload.features} "
        f"prediction={prediction} model_version={model_version}"
    )

    REQUEST_LATENCY.observe(time.perf_counter() - start)

    return PredictResponse(
        prediction=prediction,
        model_version=model_version,
        inference_time_ms=inference_time_ms,
    )


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)