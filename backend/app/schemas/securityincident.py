from pydantic import BaseModel


class SecurityIncidentResponse(BaseModel):

    id: int
    incident_name: str
    severity: str

    class Config:
        from_attributes = True


class SecurityIncidentCreate(BaseModel):

    incident_name: str
    severity: str


class SecurityIncidentUpdate(BaseModel):

    incident_name: str | None = None
    severity: str | None = None