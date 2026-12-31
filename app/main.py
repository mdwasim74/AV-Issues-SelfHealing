
from fastapi import FastAPI

app = FastAPI(
    title="AV-Issues-SelfHealing",
    description="AI-assisted AV/UC incident diagnosis and controlled remediation prototype.",
    version="0.1.0",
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
