"""Validação de envelopes de evento — contrato em templates/event-payload.json."""
from __future__ import annotations

from typing import Any

REQUIRED_FIELDS = (
    "event_id",
    "event_name",
    "tenant_id",
    "correlation_id",
    "payload",
)


class EnvelopeError(ValueError):
    """Envelope inválido ou incompatível com o worker."""


def validate_envelope(envelope: dict[str, Any], *, require_tenant: bool = True) -> None:
    if not isinstance(envelope, dict):
        raise EnvelopeError("envelope must be a dict")

    for field in REQUIRED_FIELDS:
        if field not in envelope:
            raise EnvelopeError(f"missing required field: {field}")

    event_name = envelope.get("event_name", "")
    if not isinstance(event_name, str) or "." not in event_name:
        raise EnvelopeError("event_name must follow entidade.acao pattern")

    if require_tenant and not envelope.get("tenant_id"):
        raise EnvelopeError("tenant_id is required")

    payload = envelope.get("payload")
    if payload is not None and not isinstance(payload, dict):
        raise EnvelopeError("payload must be a dict")


def assert_event_allowed(envelope: dict[str, Any], allowed: frozenset[str]) -> None:
    name = envelope["event_name"]
    if name not in allowed:
        raise EnvelopeError(f"event {name!r} not handled by this worker; allowed: {sorted(allowed)}")


def require_payload_keys(payload: dict[str, Any], *keys: str) -> None:
    missing = [k for k in keys if k not in payload or payload[k] in (None, "")]
    if missing:
        raise EnvelopeError(f"payload missing required keys: {missing}")
