import os
import time

from fastapi import FastAPI, Request, Response
from prometheus_client import (
    CONTENT_TYPE_LATEST,
    Counter,
    Histogram,
    generate_latest,
)

APP_VERSION = os.getenv("APP_VERSION", "0.1.0")

REQUEST_COUNT = Counter(
    "titanops_http_requests_total",
    "Total HTTP requests",
    ["method", "status_code"],
)

REQUEST_DURATION = Histogram(
    "titanops_http_request_duration_seconds",
    "HTTP request duration",
    ["method"],
)

app = FastAPI(
    title="TitanOps Control API",
    description="Infrastructure management and observability API",
    version=APP_VERSION,
)


@app.middleware("http")
async def observe_requests(request: Request, call_next):
    start = time.perf_counter()

    try:
        response = await call_next(request)
    except Exception:
        REQUEST_COUNT.labels(
            method=request.method,
            status_code="500",
        ).inc()
        REQUEST_DURATION.labels(
            method=request.method
        ).observe(time.perf_counter() - start)
        raise

    REQUEST_COUNT.labels(
        method=request.method,
        status_code=str(response.status_code),
    ).inc()

    REQUEST_DURATION.labels(
        method=request.method
    ).observe(time.perf_counter() - start)

    return response


@app.get("/health", tags=["Operations"])
async def health():
    return {"status": "healthy"}


@app.get("/ready", tags=["Operations"])
async def readiness():
    return {
        "status": "ready",
        "checks": {
            "application": "ok"
        },
    }


@app.get("/version", tags=["Operations"])
async def version():
    return {
        "name": "titanops",
        "version": APP_VERSION,
        "environment": os.getenv("APP_ENV", "development"),
    }


@app.get("/metrics", include_in_schema=False)
async def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST,
    )
