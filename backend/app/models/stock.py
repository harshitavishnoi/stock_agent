"""
SQLAlchemy ORM models for stock market data.
These define the core database schema for the platform.
"""

import uuid
from datetime import datetime, timezone
from sqlalchemy import (
    Column, String, Float, BigInteger, DateTime, Date,
    Integer, Boolean, Text, Index, UniqueConstraint,
)
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base


class Stock(Base):
    """Represents a tracked stock/security."""
    __tablename__ = "stocks"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    symbol = Column(String(20), unique=True, nullable=False, index=True)
    name = Column(String(255), nullable=False)
    exchange = Column(String(20), nullable=False)  # NSE, BSE, NYSE, NASDAQ
    sector = Column(String(100))
    industry = Column(String(100))
    market_cap = Column(BigInteger)
    currency = Column(String(10), default="USD")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    def __repr__(self):
        return f"<Stock {self.symbol} ({self.exchange})>"


class StockPrice(Base):
    """Historical OHLCV price data for a stock."""
    __tablename__ = "stock_prices"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    symbol = Column(String(20), nullable=False, index=True)
    date = Column(Date, nullable=False, index=True)
    open = Column(Float)
    high = Column(Float)
    low = Column(Float)
    close = Column(Float)
    adj_close = Column(Float)
    volume = Column(BigInteger)
    dividends = Column(Float, default=0.0)
    stock_splits = Column(Float, default=0.0)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    __table_args__ = (
        UniqueConstraint("symbol", "date", name="uq_symbol_date"),
        Index("ix_symbol_date", "symbol", "date"),
    )

    def __repr__(self):
        return f"<StockPrice {self.symbol} {self.date}>"


class TechnicalIndicator(Base):
    """Computed technical indicators for a stock on a given date."""
    __tablename__ = "technical_indicators"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    symbol = Column(String(20), nullable=False, index=True)
    date = Column(Date, nullable=False, index=True)

    # Moving Averages
    sma_20 = Column(Float)
    sma_50 = Column(Float)
    sma_200 = Column(Float)
    ema_12 = Column(Float)
    ema_26 = Column(Float)

    # Oscillators
    rsi_14 = Column(Float)
    macd = Column(Float)
    macd_signal = Column(Float)
    macd_histogram = Column(Float)
    stochastic_k = Column(Float)
    stochastic_d = Column(Float)

    # Volatility
    bollinger_upper = Column(Float)
    bollinger_middle = Column(Float)
    bollinger_lower = Column(Float)
    atr_14 = Column(Float)

    # Volume
    vwap = Column(Float)
    obv = Column(Float)

    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    __table_args__ = (
        UniqueConstraint("symbol", "date", name="uq_indicator_symbol_date"),
        Index("ix_indicator_symbol_date", "symbol", "date"),
    )


class Prediction(Base):
    """AI model predictions for stocks."""
    __tablename__ = "predictions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    symbol = Column(String(20), nullable=False, index=True)
    prediction_date = Column(Date, nullable=False)
    target_date = Column(Date, nullable=False)
    model_name = Column(String(100), nullable=False)
    model_version = Column(String(50))

    # Predictions
    predicted_price = Column(Float)
    predicted_direction = Column(String(10))  # bullish, bearish, sideways
    confidence_score = Column(Float)

    # Recommendation
    recommendation = Column(String(10))  # buy, sell, hold
    entry_price = Column(Float)
    target_price = Column(Float)
    stop_loss = Column(Float)
    risk_level = Column(String(20))  # low, medium, high
    expected_roi = Column(Float)

    # Actuals (filled after target_date)
    actual_price = Column(Float)
    actual_direction = Column(String(10))
    prediction_accuracy = Column(Float)

    explanation = Column(Text)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    __table_args__ = (
        Index("ix_pred_symbol_date", "symbol", "prediction_date"),
    )


class MarketSentiment(Base):
    """Aggregated market sentiment scores."""
    __tablename__ = "market_sentiment"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    symbol = Column(String(20), index=True)  # NULL = overall market
    date = Column(Date, nullable=False, index=True)

    # Sentiment Scores (-1.0 to 1.0)
    news_sentiment = Column(Float)
    social_sentiment = Column(Float)
    reddit_sentiment = Column(Float)
    twitter_sentiment = Column(Float)
    overall_sentiment = Column(Float)

    # Fear & Greed
    fear_greed_index = Column(Float)

    # Volume of sources
    news_count = Column(Integer, default=0)
    social_mentions = Column(Integer, default=0)

    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    __table_args__ = (
        UniqueConstraint("symbol", "date", name="uq_sentiment_symbol_date"),
    )


class WatchlistItem(Base):
    """User watchlist entries (for future auth integration)."""
    __tablename__ = "watchlist_items"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), index=True)  # Future: FK to users table
    symbol = Column(String(20), nullable=False)
    added_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    notes = Column(Text)

    __table_args__ = (
        UniqueConstraint("user_id", "symbol", name="uq_watchlist_user_symbol"),
    )
