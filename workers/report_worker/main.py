"""Report worker — queue.report / dlq.report"""
from __future__ import annotations

from typing import Any

from workers._base.envelope import require_payload_keys
from workers._base.worker_base import WorkerBase

REPORT_EVENTS = frozenset({"report.requested", "report.generated"})


class ReportWorker(WorkerBase):
    queue_name = "queue.report"
    dlq_name = "dlq.report"
    supported_events = REPORT_EVENTS

    async def handle(self, envelope: dict[str, Any]) -> None:
        payload = envelope["payload"]
        require_payload_keys(payload, "report_type", "format")
        fmt = payload["format"]
        if fmt not in ("pdf", "csv", "xlsx"):
            raise ValueError(f"unsupported report format: {fmt}")
        # PDFs grandes → Object Storage + metadados no banco (skill inova-cdn-object-storage)
