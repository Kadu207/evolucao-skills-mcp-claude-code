"""Billing worker — queue.billing / dlq.billing"""
from __future__ import annotations

from typing import Any

from workers._base.envelope import require_payload_keys
from workers._base.worker_base import WorkerBase

BILLING_EVENTS = frozenset(
    {
        "invoice.created",
        "invoice.generated",
        "invoice.paid",
        "billing.recurrence",
    }
)


class BillingWorker(WorkerBase):
    queue_name = "queue.billing"
    dlq_name = "dlq.billing"
    supported_events = BILLING_EVENTS

    async def handle(self, envelope: dict[str, Any]) -> None:
        payload = envelope["payload"]
        require_payload_keys(payload, "invoice_id")
        # Geração cobrança, boleto, recorrência — persistir estado por tenant
        _amount = payload.get("amount_cents")
