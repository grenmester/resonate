from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas import DatabaseHealthCheck, HealthCheck

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/", response_model=HealthCheck)
async def health_check() -> HealthCheck:
    return HealthCheck(status="healthy", service="resonate-api")


@router.get("/db", response_model=DatabaseHealthCheck)
async def database_health_check(db: AsyncSession = Depends(get_db)) -> DatabaseHealthCheck:
    try:
        await db.execute(text("SELECT 1"))
        return DatabaseHealthCheck(status="healthy", database="connected")
    except Exception as e:
        return DatabaseHealthCheck(status="unhealthy", database="disconnected", error=str(e))
