"""
Basic API tests for the StockAI backend.
"""

import pytest
from httpx import AsyncClient, ASGITransport
from main import app


@pytest.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac


@pytest.mark.asyncio
async def test_root(client):
    """Test root endpoint returns app info."""
    response = await client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["app"] == "StockAI"
    assert data["status"] == "running"


@pytest.mark.asyncio
async def test_market_overview(client):
    """Test market overview returns valid data."""
    response = await client.get("/api/v1/market/overview")
    assert response.status_code == 200
    data = response.json()
    assert "indices" in data
    assert "top_gainers" in data
    assert "top_losers" in data
    assert len(data["indices"]) > 0


@pytest.mark.asyncio
async def test_stock_info(client):
    """Test stock info endpoint."""
    response = await client.get("/api/v1/market/stock/AAPL")
    assert response.status_code == 200
    data = response.json()
    assert data["symbol"] == "AAPL"


@pytest.mark.asyncio
async def test_trending_stocks(client):
    """Test trending stocks endpoint."""
    response = await client.get("/api/v1/market/trending")
    assert response.status_code == 200
    data = response.json()
    assert "trending" in data
