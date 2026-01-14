from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class Message(BaseModel):
    message: str


class HealthCheck(BaseModel):
    status: str
    service: str


class DatabaseHealthCheck(BaseModel):
    status: str
    database: str
    error: str | None = None


class Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class CreateSongRequest(BaseModel):
    title: str
    content: str
    artist: str | None = None
    key: str | None = None
    bpm: int | None = None


class ListSongsResponse(Response):
    songs: list[GetSongResponse]


class GetSongResponse(Response):
    id: UUID
    title: str
    content: str
    artist: str | None
    key: str | None
    bpm: int | None
    created_at: datetime
    updated_at: datetime


class UpdateSongRequest(BaseModel):
    title: str | None = None
    content: str | None = None
    artist: str | None = None
    key: str | None = None
    bpm: int | None = None
