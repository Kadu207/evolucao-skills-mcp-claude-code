"""Testes de envelope e workers de negócio."""
import asyncio
import json

import pytest

from workers._base.envelope import EnvelopeError, validate_envelope
from workers._base.registry import WORKER_REGISTRY, list_workers
from workers.email_worker.main import EmailWorker
from workers.payment_worker.main import PaymentWorker


def test_registry_has_eleven_workers():
    assert len(WORKER_REGISTRY) == 11
    names = {row["key"] for row in list_workers()}
    assert names == {
        "email",
        "whatsapp",
        "notification",
        "billing",
        "payment",
        "ocr",
        "ai",
        "report",
        "audit",
        "integration",
        "backup",
    }


def test_validate_envelope_requires_dot_notation():
    with pytest.raises(EnvelopeError):
        validate_envelope(
            {
                "event_id": "1",
                "event_name": "invalid",
                "tenant_id": "t1",
                "correlation_id": "c1",
                "payload": {},
            }
        )


def test_email_worker_rejects_wrong_event():
    worker = EmailWorker()
    raw = json.dumps(
        {
            "event_id": "e1",
            "event_name": "invoice.paid",
            "tenant_id": "t1",
            "correlation_id": "c1",
            "payload": {"to": "a@b.com", "subject": "Hi"},
        }
    ).encode()
    assert asyncio.run(worker.process(raw)) is False


def test_email_worker_accepts_valid_event():
    worker = EmailWorker()
    raw = json.dumps(
        {
            "event_id": "e1",
            "event_name": "email.requested",
            "tenant_id": "t1",
            "correlation_id": "c1",
            "payload": {"to": "a@b.com", "subject": "Hi", "body": "test"},
        }
    ).encode()
    assert asyncio.run(worker.process(raw)) is True


def test_payment_worker_requires_valid_status():
    worker = PaymentWorker()
    raw = json.dumps(
        {
            "event_id": "e2",
            "event_name": "payment.received",
            "tenant_id": "t1",
            "correlation_id": "c1",
            "payload": {"payment_id": "p1", "status": "bogus"},
        }
    ).encode()
    assert asyncio.run(worker.process(raw)) is False
