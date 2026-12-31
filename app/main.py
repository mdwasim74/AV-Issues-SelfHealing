

import uuid

from fastapi import FastAPI
from app.models import IncidentCreate
from app.database import get_connection, initialize_database

app = FastAPI(
    title="AV-Issues-SelfHealing",
    description="AI-assisted AV/UC incident diagnosis and controlled remediation prototype.",
    version="0.3.0",
)


@app.on_event("startup")
def startup_event():
    initialize_database()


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

    incident_id = f"INC-{uuid.uuid4().hex[:8].upper()}"

    connection = get_connection()

    connection.execute(
        """
        INSERT INTO incidents (
            incident_id,
            room_name,
            device_name,
            alert_type,
            last_seen,
            source,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            incident_id,
            incident.room_name,
            incident.device_name,
            incident.alert_type,
            incident.last_seen.isoformat(),
            incident.source,
            "RECEIVED",
        ),
    )

    connection.commit()
    connection.close()

    return {
        "message": "Incident received successfully",
        "incident_id": incident_id,
        "status": "RECEIVED",
        "incident": incident
    }
