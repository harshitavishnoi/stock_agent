"""
Pydantic schemas for stock-related API requests and responses.
"""

from datetime import date, datetime
from typing import Optional, List
from pydantic import BaseModel, Field
from uuid import UUID


# ── Stock ────────────────────────────────────────────────
class StockBase(BaseModel):
    symbol: str = Field(..., max_length=20, description="Ticker symbol")
    name: str = Field(..., max_length=255, description="Company name")
    exchange: str = Field(..., max_length=20, description="Exchange (NSE, NYSE, etc.)")
    sector: Optional[str] = None
    industry: Optional[str] = None
    currency: str = "USD"


class StockCreate(StockBase):
    pass


class StockResponse(StockBase):
    id: UUID
    market_cap: Optional[int] = None
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


# ── Stock Price ──────────────────────────────────────────
class StockPriceBase(BaseModel):
    symbol: str
    date: date
    open: Optional[float] = None
    high: Optional[float] = None
    low: Optional[float] = None
    close: Optional[float] = None
    adj_close: Optional[float] = None
    volume: Optional[int] = None


class StockPriceResponse(StockPriceBase):
    id: UUID
    dividends: float = 0.0
    stock_splits: float = 0.0

    model_config = {"from_attributes": True}


class StockPriceOHLC(BaseModel):
    """Simplified OHLC for chart rendering."""
    date: date
    open: float
    high: float
    low: float
    close: float
    volume: int


# ── Technical Indicators ────────────────────────────────
class TechnicalIndicatorResponse(BaseModel):
    symbol: str
    date: date
    sma_20: Optional[float] = None
    sma_50: Optional[float] = None
    sma_200: Optional[float] = None
    ema_12: Optional[float] = None
    ema_26: Optional[float] = None
    rsi_14: Optional[float] = None
    macd: Optional[float] = None
    macd_signal: Optional[float] = None
    bollinger_upper: Optional[float] = None
    bollinger_middle: Optional[float] = None
    bollinger_lower: Optional[float] = None
    atr_14: Optional[float] = None
    vwap: Optional[float] = None

    model_config = {"from_attributes": True}


# ── Prediction ───────────────────────────────────────────
class PredictionResponse(BaseModel):
    id: UUID
    symbol: str
    prediction_date: date
    target_date: date
    model_name: str
    predicted_price: Optional[float] = None
    predicted_direction: Optional[str] = None
    confidence_score: Optional[float] = None
    recommendation: Optional[str] = None
    entry_price: Optional[float] = None
    target_price: Optional[float] = None
    stop_loss: Optional[float] = None
    risk_level: Optional[str] = None
    expected_roi: Optional[float] = None
    explanation: Optional[str] = None

    model_config = {"from_attributes": True}


# ── Market Overview ──────────────────────────────────────
class MarketIndex(BaseModel):
    """A single market index snapshot."""
    symbol: str
    name: str
    price: float
    change: float
    change_percent: float
    volume: Optional[int] = None


class MarketOverview(BaseModel):
    """Aggregated market overview for the dashboard."""
    indices: List[MarketIndex] = []
    top_gainers: List[dict] = []
    top_losers: List[dict] = []
    most_active: List[dict] = []
    market_status: str = "unknown"  # open, closed, pre-market, after-hours
    last_updated: datetime


class SentimentScore(BaseModel):
    """Market or stock sentiment score."""
    symbol: Optional[str] = None
    overall: float = Field(..., ge=-1.0, le=1.0)
    news: Optional[float] = None
    social: Optional[float] = None
    fear_greed: Optional[float] = Field(None, ge=0, le=100)
    label: str = "neutral"  # extreme_fear, fear, neutral, greed, extreme_greed


# ── Health ───────────────────────────────────────────────
class HealthResponse(BaseModel):
    status: str = "ok"
    version: str
    environment: str
    services: dict = {}
