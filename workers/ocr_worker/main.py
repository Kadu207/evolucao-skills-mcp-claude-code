"""OCR worker — queue.ocr / dlq.ocr"""
from __future__ import annotations

from typing import Any

from workers._base.envelope import require_payload_keys
from workers._base.worker_base import WorkerBase

OCR_EVENTS = frozenset({"ocr.requested", "document.uploaded"})


class OcrWorker(WorkerBase):
    queue_name = "queue.ocr"
    dlq_name = "dlq.ocr"
    supported_events = OCR_EVENTS

    async def handle(self, envelope: dict[str, Any]) -> None:
        payload = envelope["payload"]
        require_payload_keys(payload, "file_id", "document_type")
        doc_type = payload["document_type"]
        if doc_type not in ("boleto", "nf", "invoice", "generic"):
            raise ValueError(f"unsupported document_type: {doc_type}")
        # OCR externo — circuit breaker recomendado para API terceira
