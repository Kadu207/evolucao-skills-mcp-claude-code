"""Audit worker — queue.audit / dlq.audit"""
from __future__ import annotations

from typing import Any

from workers._base.envelope import require_payload_keys
from workers._base.worker_base import WorkerBase

AUDIT_EVENTS = frozenset(
    {
        "audit.created",
        "audit.log.created",
        "lgpd.access",
        "lgpd.deletion",
    }
)


class AuditWorker(WorkerBase):
    queue_name = "queue.audit"
    dlq_name = "dlq.audit"
    supported_events = AUDIT_EVENTS

    async def handle(self, envelope: dict[str, Any]) -> None:
        payload = envelope["payload"]
        require_payload_keys(payload, "action")
        # Persistir em audit_logs (tenant_id do envelope, nunca do payload alone)
        _actor_id = payload.get("actor_id")
        _metadata = payload.get("metadata", {})
