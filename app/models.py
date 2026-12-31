from pydantic import BaseModel
from datetime import datetime


class IncidentCreate(BaseModel):
    room_name: str
    device_name: str
    alert_type: str
    last_seen: datetime
    source: str
