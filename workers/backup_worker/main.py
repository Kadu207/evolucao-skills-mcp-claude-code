"""Backup worker — queue.backup / dlq.backup"""
from __future__ import annotations

from typing import Any

from workers._base.envelope import require_payload_keys
from workers._base.worker_base import WorkerBase

BACKUP_EVENTS = frozenset({"backup.started", "backup.scheduled", "tenant.created"})


class BackupWorker(WorkerBase):
    queue_name = "queue.backup"
    dlq_name = "dlq.backup"
    supported_events = BACKUP_EVENTS

    async def handle(self, envelope: dict[str, Any]) -> None:
        payload = envelope["payload"]
        require_payload_keys(payload, "scope")
        scope = payload["scope"]
        if scope not in ("tenant", "database", "files"):
            raise ValueError(f"unsupported backup scope: {scope}")
        # Backup automatizado — política de retenção em specs/08-lgpd-security.md
