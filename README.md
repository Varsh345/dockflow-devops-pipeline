# DevOps Python Demo

A minimal FastAPI application demonstrating a **CI/CD pipeline** with **Docker** and **GitHub Actions**. The app is containerized and automatically built and pushed to Docker Hub on every push to `main`.

---

## Project Overview

This project showcases:

- **FastAPI** REST API with root, health, and metrics endpoints
- **Docker** containerization with a production-style Dockerfile
- **Docker Compose** for local development
- **GitHub Actions** workflow that builds and pushes the image to Docker Hub on push to `main`

Use it as a template for wiring Python backends into a simple build-and-push pipeline.

---

## Architecture Diagram Explanation

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           Developer workflow                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   Developer                GitHub                    Docker Hub               │
│       │                       │                          │                   │
│       │  git push origin main │                          │                   │
│       │─────────────────────>│                          │                   │
│       │                       │                          │                   │
│       │                       │  Trigger workflow        │                   │
│       │                       │  (on push to main)       │                   │
│       │                       │                          │                   │
│       │                       │  1. Checkout repo        │                   │
│       │                       │  2. Set up Docker        │                   │
│       │                       │  3. Log in (secrets)     │                   │
│       │                       │  4. Build image          │                   │
│       │                       │  5. Tag image            │                   │
│       │                       │  6. Push image           │                   │
│       │                       │─────────────────────────>│                   │
│       │                       │                          │                   │
│       │                       │  Image: username/devops-python-demo:latest   │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│                          Local / runtime                                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   Docker Host (local or server)                                              │
│   ┌─────────────────────────────────────────────────────────────────────┐   │
│   │  Container: devops-python-demo-api                                   │   │
│   │  - FastAPI app (uvicorn on port 8000)                                │   │
│   │  - GET /       → {"message": "DevOps demo running"}                  │   │
│   │  - GET /health → {"status": "healthy"}                               │   │
│   │  - GET /metrics → Prometheus text format                             │   │
│   └─────────────────────────────────────────────────────────────────────┘   │
│   Port 8000 → host:8000                                                      │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

- **Left**: You push to `main`; GitHub Actions runs the workflow, builds the Docker image, and pushes it to Docker Hub.
- **Right**: The same image can be run anywhere (locally with Compose, or on a server/ Kubernetes) and exposes the API on port 8000.

---

## How to Run Locally

### Option 1: Docker Compose (recommended)

```bash
# From the project root (devops-python-demo/)
docker-compose up --build
```

API base URL: **http://localhost:8000**

- **http://localhost:8000/** — welcome message  
- **http://localhost:8000/health** — health check  
- **http://localhost:8000/metrics** — Prometheus metrics  
- **http://localhost:8000/docs** — Swagger UI (FastAPI default)

### Option 2: Docker only

```bash
docker build -t devops-python-demo .
docker run -p 8000:8000 devops-python-demo
```

### Option 3: Python (no Docker)

```bash
cd app
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

---

## How CI/CD Works

1. **Trigger**: Push (or merge) to the `main` branch.
2. **Workflow** (`.github/workflows/cicd.yml`):
   - **Checkout** the repository.
   - **Set up Docker** on the runner.
   - **Log in to Docker Hub** using GitHub secrets:
     - `DOCKER_USERNAME` — your Docker Hub username  
     - `DOCKER_PASSWORD` — your Docker Hub password or access token (preferred)
   - **Build** the image and **tag** it as `username/devops-python-demo:latest`.
   - **Push** the image to Docker Hub.

3. **Secrets**: In your GitHub repo go to **Settings → Secrets and variables → Actions** and add:
   - `DOCKER_USERNAME`
   - `DOCKER_PASSWORD`

After a successful run, you can run the app anywhere with:

```bash
docker run -p 8000:8000 <DOCKER_USERNAME>/devops-python-demo:latest
```

---

## API Endpoints

| Method | Path     | Description                          |
|--------|----------|--------------------------------------|
| GET    | `/`      | Returns `{"message": "DevOps demo running"}` |
| GET    | `/health`| Returns `{"status": "healthy"}`      |
| GET    | `/metrics` | Prometheus metrics (text format)   |

---

## Project Structure

```
devops-python-demo/
├── app/
│   ├── main.py           # FastAPI app and routes
│   └── requirements.txt  # Python dependencies
├── .github/
│   └── workflows/
│       └── cicd.yml      # GitHub Actions: build & push to Docker Hub
├── Dockerfile            # Production-style image (Python 3.10-slim, uvicorn)
├── docker-compose.yml    # Local run with healthcheck
└── README.md
```

---

## Future Improvements

- **Prometheus monitoring**: Scrape `/metrics` with Prometheus; add more metrics (latency, errors) as needed.
- **Grafana dashboards**: Point Grafana to Prometheus and build dashboards for request rate, latency, and health.
- **Kubernetes deployment**: Add Kubernetes manifests (Deployment, Service, Ingress) and optionally a second workflow to build and deploy to a cluster (e.g. with `kubectl` or Helm).

---

## License

MIT (or your choice). Use and adapt as needed for demos and learning.
