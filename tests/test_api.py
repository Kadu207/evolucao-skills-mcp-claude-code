import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app


@pytest.mark.asyncio
async def test_health():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        r = await client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


@pytest.mark.asyncio
async def test_publish_event_requires_dot_notation():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        r = await client.post(
            "/api/v1/events/publish",
            json={"event_name": "invalid", "tenant_id": "t1", "payload": {}},
        )
    assert r.status_code == 400


@pytest.mark.asyncio
async def test_publish_event_success():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        r = await client.post(
            "/api/v1/events/publish",
            json={"event_name": "invoice.paid", "tenant_id": "t1", "payload": {"amount": 100}},
        )
    assert r.status_code == 200
    data = r.json()
    assert data["queued"] is True
    assert data["envelope"]["event_name"] == "invoice.paid"
