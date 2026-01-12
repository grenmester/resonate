from pydantic import BaseModel


class Message(BaseModel):
    message: str


class HealthCheck(BaseModel):
    status: str
    service: str


class DatabaseHealthCheck(BaseModel):
    status: str
    database: str
    error: str | None = None
