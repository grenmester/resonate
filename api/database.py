from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from config import settings
from models import Song

async_engine = create_async_engine(settings.DATABASE_URL, echo=settings.DATABASE_DEBUG)
async_session = async_sessionmaker(async_engine, expire_on_commit=False)


async def create_db_and_tables() -> None:
    async with async_engine.begin() as conn:
        await conn.run_sync(Song.metadata.create_all)
