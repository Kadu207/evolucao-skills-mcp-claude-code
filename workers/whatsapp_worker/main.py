"""WhatsApp worker — queue.whatsapp / dlq.whatsapp"""
from __future__ import annotations

from typing import Any

from workers._base.envelope import require_payload_keys
from workers._base.worker_base import WorkerBase

WHATSAPP_EVENTS = frozenset({"whatsapp.requested", "whatsapp.received"})


class WhatsappWorker(WorkerBase):
    queue_name = "queue.whatsapp"
    dlq_name = "dlq.whatsapp"
    supported_events = WHATSAPP_EVENTS

    async def handle(self, envelope: dict[str, Any]) -> None:
        payload = envelope["payload"]
        require_payload_keys(payload, "to", "message")
        # Integração Chatwoot/N8N — registrar status de entrega por tenant
        _provider = payload.get("provider", "default")
