from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config import settings
from database import async_engine, create_db_and_tables
from routers import health, songs
from schemas import Message


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None]:
    await create_db_and_tables()
    yield
    await async_engine.dispose()


app = FastAPI(
    title=settings.title,
    version=settings.version,
    description=settings.description,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(songs.router)


@app.get("/", response_model=Message)
async def root() -> Message:
    return Message(message="Resonate API - Worship Setlist Management")


if __name__ == "__main__":
    uvicorn.run(app, host=settings.HOST, port=settings.PORT)
