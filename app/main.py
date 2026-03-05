"""
DevOps Demo - FastAPI Application

A minimal REST API demonstrating CI/CD with Docker and GitHub Actions.
Endpoints are designed for health checks, root response, and future Prometheus metrics.
"""

from fastapi import FastAPI
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response

app = FastAPI(
    title="DevOps Python Demo",
    description="Demo API for CI/CD pipeline with Docker and GitHub Actions",
    version="1.0.0",
)

# Prometheus metrics (for future use - counter for request tracking)
REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP requests",
    ["method", "endpoint"],
)


@app.get("/")
async def root():
    """Root endpoint - returns a simple welcome message."""
    REQUEST_COUNT.labels(method="GET", endpoint="/").inc()
    return {"message": "DevOps demo running"}


@app.get("/health")
async def health():
    """Health check endpoint for load balancers and orchestration (e.g. Kubernetes)."""
    REQUEST_COUNT.labels(method="GET", endpoint="/health").inc()
    return {"status": "healthy"}


@app.get("/metrics")
async def metrics():
    """
    Prometheus metrics endpoint.
    Exposes metrics in Prometheus text format for scraping.
    """
    REQUEST_COUNT.labels(method="GET", endpoint="/metrics").inc()
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST,
    )
