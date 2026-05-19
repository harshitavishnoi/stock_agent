"""
StockAI Backend — FastAPI Application Entry Point.

This is the main application factory that configures:
- CORS middleware
- API routing
- Database lifecycle
- Logging
- Exception handlers
"""

import sys
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from loguru import logger

from app.core.config import settings
from app.core.database import init_db, close_db
from app.api.router import api_router


# ── Logging ──────────────────────────────────────────────
logger.remove()
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
    level="DEBUG" if settings.DEBUG else "INFO",
    colorize=True,
)
logger.add(
    "logs/stockai_{time}.log",
    rotation="10 MB",
    retention="7 days",
    level="INFO",
)


# ── Lifespan ─────────────────────────────────────────────
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown lifecycle events."""
    logger.info(f"🚀 Starting {settings.APP_NAME} [{settings.APP_ENV}]")
    logger.info(f"   API Version: {settings.API_VERSION}")
    logger.info(f"   Debug Mode:  {settings.DEBUG}")

    # Startup
    try:
        await init_db()
        logger.success("✅ Database initialized")
    except Exception as e:
        logger.warning(f"⚠️  Database initialization skipped: {e}")

    yield

    # Shutdown
    await close_db()
    logger.info("👋 Application shutdown complete")


# ── Application ──────────────────────────────────────────
app = FastAPI(
    title=f"{settings.APP_NAME} API",
    description=(
        "AI-powered Stock Market Prediction & Investment Recommendation Platform. "
        "Provides real-time market data, ML-driven predictions, and financial analytics."
    ),
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)


# ── Middleware ───────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Global Exception Handler ────────────────────────────
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal Server Error",
            "detail": str(exc) if settings.DEBUG else "An unexpected error occurred",
        },
    )


# ── Routes ───────────────────────────────────────────────
app.include_router(api_router, prefix=f"/api/{settings.API_VERSION}")


# ── Root ─────────────────────────────────────────────────
@app.get("/", tags=["Root"])
async def root():
    return {
        "app": settings.APP_NAME,
        "version": "0.1.0",
        "docs": "/docs",
        "api": f"/api/{settings.API_VERSION}",
        "status": "running",
    }


# ── Run ──────────────────────────────────────────────────
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.BACKEND_HOST,
        port=settings.BACKEND_PORT,
        reload=settings.is_development,
        workers=1 if settings.is_development else settings.BACKEND_WORKERS,
    )
