"""Notification worker — queue.notification / dlq.notification"""
from __future__ import annotations

from typing import Any

from workers._base.envelope import require_payload_keys
from workers._base.worker_base import WorkerBase

NOTIFICATION_EVENTS = frozenset(
    {
        "notification.requested",
        "notification.push",
        "user.created",
    }
)


class NotificationWorker(WorkerBase):
    queue_name = "queue.notification"
    dlq_name = "dlq.notification"
    supported_events = NOTIFICATION_EVENTS

    async def handle(self, envelope: dict[str, Any]) -> None:
        payload = envelope["payload"]
        require_payload_keys(payload, "channel", "user_id")
        channel = payload["channel"]
        if channel not in ("push", "in_app", "sms"):
            raise ValueError(f"unsupported notification channel: {channel}")
