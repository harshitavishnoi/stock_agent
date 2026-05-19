"""
Central API router — aggregates all endpoint routers.
"""

from fastapi import APIRouter
from app.api.endpoints import health, market

api_router = APIRouter()

# ── Register all endpoint routers ────────────────────────
api_router.include_router(health.router)
api_router.include_router(market.router)
