"""Integration worker — queue.integration / dlq.integration"""
from __future__ import annotations

from typing import Any

from workers._base.envelope import require_payload_keys
from workers._base.worker_base import WorkerBase

INTEGRATION_EVENTS = frozenset(
    {
        "integration.webhook",
        "integration.sync",
        "integration.external",
    }
)


class IntegrationWorker(WorkerBase):
    queue_name = "queue.integration"
    dlq_name = "dlq.integration"
    supported_events = INTEGRATION_EVENTS

    async def handle(self, envelope: dict[str, Any]) -> None:
        payload = envelope["payload"]
        require_payload_keys(payload, "integration_id", "operation")
        operation = payload["operation"]
        if operation not in ("push", "pull", "webhook"):
            raise ValueError(f"unsupported integration operation: {operation}")
        # Circuit breaker para APIs externas; timeout configurável por tenant
