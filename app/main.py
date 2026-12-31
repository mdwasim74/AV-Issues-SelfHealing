
from fastapi import FastAPI
from app.models import IncidentCreate

app = FastAPI(
    title="AV-Issues-SelfHealing",
    description="AI-assisted AV/UC incident diagnosis and controlled remediation prototype.",
    version="0.2.0",
)


@app.get("/")
def root():
    return {
        "message": "AV-Issues-SelfHealing API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/incidents")
def create_incident(incident: IncidentCreate):
    return {
        "message": "Incident received successfully",
        "incident": incident
    }
