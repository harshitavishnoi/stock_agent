"""
Health check endpoint — verifies backend, database, and cache status.
"""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from app.core.config import settings
from app.core.database import get_db
from app.schemas.stock import HealthResponse
from loguru import logger

router = APIRouter(tags=["Health"])


@router.get(
    "/health",
    response_model=HealthResponse,
    summary="Application Health Check",
    description="Returns the health status of the application and its dependent services.",
)
async def health_check(db: AsyncSession = Depends(get_db)):
    """Check health of all services."""
    services = {}

    # Check PostgreSQL
    try:
        await db.execute(text("SELECT 1"))
        services["database"] = "healthy"
    except Exception as e:
        logger.error(f"Database health check failed: {e}")
        services["database"] = "unhealthy"

    # Check Redis (placeholder for Phase 2+)
    services["redis"] = "not_configured"

    # Overall status
    all_healthy = all(v in ("healthy", "not_configured") for v in services.values())

    return HealthResponse(
        status="ok" if all_healthy else "degraded",
        version="0.1.0",
        environment=settings.APP_ENV,
        services=services,
    )
