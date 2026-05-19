"""
Market data API endpoints.
Provides stock info, prices, and market overview data.
Data fetching services will be implemented in Phase 2.
"""

from datetime import date, datetime, timezone
from typing import Optional
from fastapi import APIRouter, Query, HTTPException
from app.schemas.stock import (
    MarketOverview,
    MarketIndex,
    StockPriceOHLC,
)

router = APIRouter(prefix="/market", tags=["Market"])


@router.get(
    "/overview",
    response_model=MarketOverview,
    summary="Market Overview",
    description="Get a snapshot of global market indices, top movers, and market status.",
)
async def get_market_overview():
    """
    Returns aggregated market overview data.
    Phase 2 will connect this to live data sources.
    """
    # Placeholder data — will be replaced with live feeds in Phase 2
    indices = [
        MarketIndex(symbol="^GSPC", name="S&P 500", price=5842.01, change=12.50, change_percent=0.21),
        MarketIndex(symbol="^DJI", name="Dow Jones", price=43127.88, change=-45.20, change_percent=-0.10),
        MarketIndex(symbol="^IXIC", name="NASDAQ", price=18495.75, change=85.30, change_percent=0.46),
        MarketIndex(symbol="^NSEI", name="NIFTY 50", price=24836.10, change=156.40, change_percent=0.63),
        MarketIndex(symbol="^BSESN", name="SENSEX", price=81498.52, change=503.27, change_percent=0.62),
    ]

    return MarketOverview(
        indices=indices,
        top_gainers=[
            {"symbol": "AAPL", "name": "Apple Inc.", "change_percent": 3.2, "price": 198.50},
            {"symbol": "NVDA", "name": "NVIDIA Corp.", "change_percent": 2.8, "price": 875.30},
            {"symbol": "TSLA", "name": "Tesla Inc.", "change_percent": 2.1, "price": 245.80},
        ],
        top_losers=[
            {"symbol": "META", "name": "Meta Platforms", "change_percent": -1.5, "price": 485.20},
            {"symbol": "AMZN", "name": "Amazon.com", "change_percent": -0.9, "price": 178.40},
        ],
        most_active=[
            {"symbol": "AAPL", "name": "Apple Inc.", "volume": 89_500_000, "price": 198.50},
            {"symbol": "TSLA", "name": "Tesla Inc.", "volume": 72_300_000, "price": 245.80},
        ],
        market_status="closed",
        last_updated=datetime.now(timezone.utc),
    )


@router.get(
    "/stock/{symbol}",
    summary="Get Stock Info",
    description="Get detailed information about a specific stock.",
)
async def get_stock_info(symbol: str):
    """Get stock details. Full implementation in Phase 2."""
    # Placeholder
    return {
        "symbol": symbol.upper(),
        "name": f"{symbol.upper()} Inc.",
        "exchange": "NYSE",
        "sector": "Technology",
        "industry": "Software",
        "market_cap": 3_000_000_000_000,
        "currency": "USD",
        "message": "Live data will be available in Phase 2",
    }


@router.get(
    "/stock/{symbol}/prices",
    response_model=list[StockPriceOHLC],
    summary="Get Stock Price History",
    description="Get historical OHLCV data for a stock.",
)
async def get_stock_prices(
    symbol: str,
    period: str = Query("1mo", description="Period: 1d, 5d, 1mo, 3mo, 6mo, 1y, 5y, max"),
    interval: str = Query("1d", description="Interval: 1m, 5m, 15m, 1h, 1d, 1wk, 1mo"),
):
    """Get OHLCV price history. Full implementation in Phase 2."""
    # Return empty for now — Phase 2 will fetch from DB / Yahoo Finance
    return []


@router.get(
    "/trending",
    summary="Get Trending Stocks",
    description="Get currently trending stocks based on volume and price action.",
)
async def get_trending_stocks():
    """Get trending stocks. Full implementation in Phase 2."""
    return {
        "trending": [
            {"symbol": "NVDA", "name": "NVIDIA", "reason": "AI chip demand surge", "change_percent": 4.2},
            {"symbol": "AAPL", "name": "Apple", "reason": "New product launch", "change_percent": 2.1},
            {"symbol": "TSLA", "name": "Tesla", "reason": "Earnings beat", "change_percent": 3.5},
        ],
        "message": "Live trending data will be available in Phase 2",
    }
