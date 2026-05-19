"""
Application configuration using Pydantic Settings.
Loads values from environment variables / .env file.
"""

from typing import List
from pydantic_settings import BaseSettings
from pydantic import Field
import json


class Settings(BaseSettings):
    """Global application settings."""

    # ── App ──────────────────────────────────────────────
    APP_NAME: str = "StockAI"
    APP_ENV: str = "development"
    DEBUG: bool = True
    SECRET_KEY: str = "change-me-in-production"
    API_VERSION: str = "v1"

    # ── Server ───────────────────────────────────────────
    BACKEND_HOST: str = "0.0.0.0"
    BACKEND_PORT: int = 8000
    BACKEND_WORKERS: int = 4

    # ── Database ─────────────────────────────────────────
    DATABASE_URL: str = "postgresql+asyncpg://stockai_user:stockai_password@localhost:5432/stockai"
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_DB: str = "stockai"
    POSTGRES_USER: str = "stockai_user"
    POSTGRES_PASSWORD: str = "stockai_password"

    # ── Redis ────────────────────────────────────────────
    REDIS_URL: str = "redis://localhost:6379/0"

    # ── MongoDB ──────────────────────────────────────────
    MONGO_URL: str = "mongodb://localhost:27017/stockai_docs"
    MONGO_DB: str = "stockai_docs"

    # ── External APIs ────────────────────────────────────
    ALPHA_VANTAGE_API_KEY: str = ""
    POLYGON_API_KEY: str = ""
    FINNHUB_API_KEY: str = ""
    TWELVE_DATA_API_KEY: str = ""
    NEWS_API_KEY: str = ""

    # ── JWT / Auth ───────────────────────────────────────
    JWT_SECRET_KEY: str = "jwt-secret-change-me"
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # ── ML ───────────────────────────────────────────────
    MODEL_DIR: str = "./ml_models"
    TRAINING_BATCH_SIZE: int = 64
    PREDICTION_CACHE_TTL: int = 300

    # ── CORS ─────────────────────────────────────────────
    CORS_ORIGINS: str = '["http://localhost:3000","http://localhost:8000"]'

    @property
    def cors_origins_list(self) -> List[str]:
        """Parse CORS origins from JSON string."""
        try:
            return json.loads(self.CORS_ORIGINS)
        except (json.JSONDecodeError, TypeError):
            return ["http://localhost:3000"]

    @property
    def is_development(self) -> bool:
        return self.APP_ENV == "development"

    model_config = {
        "env_file": "../.env",
        "env_file_encoding": "utf-8",
        "case_sensitive": True,
    }


# Singleton settings instance
settings = Settings()
