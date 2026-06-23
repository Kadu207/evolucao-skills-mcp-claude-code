"""AI worker — queue.ai / dlq.ai"""
from __future__ import annotations

from typing import Any

from workers._base.envelope import require_payload_keys
from workers._base.worker_base import WorkerBase

AI_EVENTS = frozenset(
    {
        "ai.analysis.requested",
        "ai.analysis.completed",
        "ocr.completed",
    }
)


class AiWorker(WorkerBase):
    queue_name = "queue.ai"
    dlq_name = "dlq.ai"
    supported_events = AI_EVENTS

    async def handle(self, envelope: dict[str, Any]) -> None:
        payload = envelope["payload"]
        require_payload_keys(payload, "task")
        task = payload["task"]
        if task not in ("classify", "summarize", "extract", "validate"):
            raise ValueError(f"unsupported ai task: {task}")
        # Nunca enviar PII a modelos externos sem anonimização (specs/08-lgpd-security.md)
