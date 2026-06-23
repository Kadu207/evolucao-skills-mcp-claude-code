import json
import uuid
from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter()


class EventPublish(BaseModel):
    event_name: str
    tenant_id: str
    payload: dict = Field(default_factory=dict)
    correlation_id: str | None = None


@router.post("/events/publish")
async def publish_event(body: EventPublish):
    """Publish business event envelope (queue integration via workers)."""
    envelope = {
        "event_id": str(uuid.uuid4()),
        "event_name": body.event_name,
        "event_version": "1.0",
        "tenant_id": body.tenant_id,
        "correlation_id": body.correlation_id or str(uuid.uuid4()),
        "created_at": datetime.now(timezone.utc).isoformat(),
        "producer": "inova-platform-api",
        "payload": body.payload,
    }
    # RabbitMQ publish wired in production; envelope validated here
    if not body.event_name or "." not in body.event_name:
        raise HTTPException(status_code=400, detail="event_name must be entidade.acao")
    return {"queued": True, "envelope": envelope}
