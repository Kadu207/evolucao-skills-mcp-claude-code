"""Email worker — queue.email / dlq.email"""
from __future__ import annotations

from typing import Any

from workers._base.envelope import require_payload_keys
from workers._base.worker_base import WorkerBase

EMAIL_EVENTS = frozenset({"email.requested", "notification.email"})


class EmailWorker(WorkerBase):
    queue_name = "queue.email"
    dlq_name = "dlq.email"
    supported_events = EMAIL_EVENTS

    async def handle(self, envelope: dict[str, Any]) -> None:
        payload = envelope["payload"]
        require_payload_keys(payload, "to", "subject")
        # Integração SMTP: usar credenciais de ambiente, nunca hardcoded
        _template_id = payload.get("template_id")
        _body = payload.get("body", "")
