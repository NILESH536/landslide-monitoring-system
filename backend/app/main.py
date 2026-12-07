from fastapi import FastAPI

app = FastAPI(
    title="Landslide Monitoring API",
    description="Starter API for the landslide monitoring project",
    version="0.1.0",
)

@app.get("/")
def root():
    return {
        "project": "Landslide Monitoring System",
        "status": "running",
        "stage": "starter scaffold",
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/api/v1/risk")
def risk_status():
    # Placeholder until the risk engine and ML components are integrated.
    return {
        "risk_level": "unknown",
        "message": "Connect the susceptibility and rainfall models to calculate risk.",
    }
