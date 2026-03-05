# DockFlow — DevOps Pipeline

**dockflow-devops-pipeline** is a minimal FastAPI app that demonstrates a full CI/CD pipeline with Docker and GitHub Actions. Every push to `main` builds a container image and pushes it to Docker Hub.

---

## What's in this repo

| Item | Description |
|------|-------------|
| **app/** | FastAPI source and dependencies |
| **.github/workflows/** | GitHub Actions CI/CD workflow |
| **Dockerfile** | Production-style container build |
| **docker-compose.yml** | Run the API locally |
| **.dockerignore** | Keeps Docker build context small |

---

## Architecture

**Developer workflow**

1. You run **`git push origin main`**.
2. GitHub runs the workflow on push to **main**:
   - Checkout repo  
   - Set up Docker  
   - **Log in to Docker Hub** (using `DOCKER_USERNAME` and `DOCKER_PASSWORD` from GitHub Secrets)  
   - Build image → Tag → Push to Docker Hub  
3. Image is available as **`username/devops-python-demo:latest`** on Docker Hub.

**Runtime**

The app runs in a container (locally with Compose or on any Docker host):

- **Container:** FastAPI app served by Uvicorn on port **8000**
- **Endpoints:** `/` (welcome), `/health` (health check), `/metrics` (Prometheus)
- **Port:** `8000` → host `8000`

---

## Run locally

**With Docker Compose (recommended)**

```bash
docker-compose up --build
```

Then open **http://localhost:8000** (API) and **http://localhost:8000/docs** (Swagger UI).

**With Docker only**

```bash
docker build -t dockflow-devops-pipeline .
docker run -p 8000:8000 dockflow-devops-pipeline
```

**With Python (no Docker)**

```bash
cd app
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

---

## CI/CD (GitHub Actions)

- **Trigger:** Push to the **main** branch.
- **Workflow file:** `.github/workflows/cicd.yml`

**Steps:** Checkout → Set up Docker → Log in to Docker Hub (secrets) → Build → Tag → Push.

**Required GitHub Secrets** (Settings → Secrets and variables → Actions):

| Secret | Value |
|--------|--------|
| `DOCKER_USERNAME` | Your Docker Hub username |
| `DOCKER_PASSWORD` | Your Docker Hub password or access token |

After a successful run:

```bash
docker run -p 8000:8000 <DOCKER_USERNAME>/devops-python-demo:latest
```

---

## API

| Method | Path | Response |
|--------|------|----------|
| GET | `/` | `{"message": "DevOps demo running"}` |
| GET | `/health` | `{"status": "healthy"}` |
| GET | `/metrics` | Prometheus text format |

---

## Repository structure

```
dockflow-devops-pipeline/
├── .github/
│   └── workflows/      # CI/CD pipeline
├── app/
│   ├── main.py         # FastAPI app
│   └── requirements.txt
├── .dockerignore
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

## Possible next steps

- **Prometheus** — Scrape `/metrics` and add more metrics.
- **Grafana** — Dashboards for latency, request rate, health.
- **Kubernetes** — Deploy with manifests or Helm.

---

*DockFlow — DevOps pipeline demo. Use and adapt as needed.*
