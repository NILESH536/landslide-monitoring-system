# Landslide Monitoring System

Starter repository scaffold for local development and deployment preparation.

## Current local demo

The backend is a placeholder FastAPI service. It does not yet calculate landslide risk.
The ML, rainfall, telemetry, frontend, data-pipeline, and monitoring folders are integration
locations for the respective team members' deliverables.

## Build and run the backend image

From the repository root:

```powershell
docker build -t landslide-backend:0.1 ./backend
docker run --name landslide-backend -p 8000:8000 landslide-backend:0.1
```

Open:
- http://localhost:8000
- http://localhost:8000/health
- http://localhost:8000/docs

Stop and remove the demo container:

```powershell
docker stop landslide-backend
docker rm landslide-backend
```

## Docker Compose

```powershell
docker compose -f .\docker\docker-compose.yml up --build -d
docker compose -f .\docker\docker-compose.yml ps
docker compose -f .\docker\docker-compose.yml down
```

## Team integration contracts

Before integrating each component, record its owner, startup command, dependencies,
configuration/environment variables, ports, input/output formats, CPU/RAM/storage needs,
and health-check method in `docs/`.

Do not commit credentials, private datasets, or `.env` files.
