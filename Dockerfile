# =============================================================================
# Production-ready Dockerfile for DevOps Python Demo
# - Multi-stage not required for this demo; single stage keeps it simple
# - Uses slim image for smaller footprint and faster pulls
# =============================================================================

FROM python:3.10-slim

# Create non-root user for security (production best practice)
RUN addgroup --system app && adduser --system --group app

WORKDIR /app

# Install dependencies first (better layer caching when code changes)
COPY app/requirements.txt .

# --no-cache-dir reduces image size; upgrade pip for security
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app/ .

# Switch to non-root user
USER app

# Expose port for uvicorn
EXPOSE 8000

# Run FastAPI with uvicorn - bind to 0.0.0.0 for container networking
# main:app = module "main", FastAPI instance "app"
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
