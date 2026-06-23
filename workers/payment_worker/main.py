"""Payment worker — queue.payment / dlq.payment"""
from __future__ import annotations

from typing import Any

from workers._base.envelope import require_payload_keys
from workers._base.worker_base import WorkerBase

PAYMENT_EVENTS = frozenset(
    {
        "payment.received",
        "payment.webhook",
        "payment.reconciliation",
    }
)


class PaymentWorker(WorkerBase):
    queue_name = "queue.payment"
    dlq_name = "dlq.payment"
    supported_events = PAYMENT_EVENTS

    async def handle(self, envelope: dict[str, Any]) -> None:
        payload = envelope["payload"]
        require_payload_keys(payload, "payment_id", "status")
        status = payload["status"]
        if status not in ("pending", "confirmed", "failed", "refunded"):
            raise ValueError(f"invalid payment status: {status}")
        # Conciliação e baixa financeira — idempotência via event_id em processed_events
