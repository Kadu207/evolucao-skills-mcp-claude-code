"""Registro central de workers — discovery e health metadata."""
from __future__ import annotations

from typing import Type

from workers._base.worker_base import WorkerBase
from workers.ai_worker.main import AiWorker
from workers.audit_worker.main import AuditWorker
from workers.backup_worker.main import BackupWorker
from workers.billing_worker.main import BillingWorker
from workers.email_worker.main import EmailWorker
from workers.integration_worker.main import IntegrationWorker
from workers.notification_worker.main import NotificationWorker
from workers.ocr_worker.main import OcrWorker
from workers.payment_worker.main import PaymentWorker
from workers.report_worker.main import ReportWorker
from workers.whatsapp_worker.main import WhatsappWorker

WORKER_REGISTRY: dict[str, Type[WorkerBase]] = {
    "email": EmailWorker,
    "whatsapp": WhatsappWorker,
    "notification": NotificationWorker,
    "billing": BillingWorker,
    "payment": PaymentWorker,
    "ocr": OcrWorker,
    "ai": AiWorker,
    "report": ReportWorker,
    "audit": AuditWorker,
    "integration": IntegrationWorker,
    "backup": BackupWorker,
}


def list_workers() -> list[dict[str, str]]:
    rows = []
    for key, cls in WORKER_REGISTRY.items():
        inst = cls()
        rows.append(
            {
                "key": key,
                "class": cls.__name__,
                "queue": inst.queue_name,
                "dlq": inst.dlq_name,
            }
        )
    return rows
