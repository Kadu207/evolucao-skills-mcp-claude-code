"""Base para workers de negócio — fila, DLQ, logs estruturados, validação."""
from __future__ import annotations

import json
import logging
from abc import ABC, abstractmethod
from typing import Any

from workers._base.envelope import EnvelopeError, assert_event_allowed, validate_envelope

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger("inova.worker")


class WorkerBase(ABC):
    queue_name: str = "queue.default"
    dlq_name: str = "dlq.default"
    max_retries: int = 3
    supported_events: frozenset[str] | None = None
    require_tenant: bool = True

    @abstractmethod
    async def handle(self, envelope: dict[str, Any]) -> None:
        """Processa evento já validado. Levantar exceção para retry/DLQ."""

    def validate(self, envelope: dict[str, Any]) -> None:
        validate_envelope(envelope, require_tenant=self.require_tenant)
        if self.supported_events is not None:
            assert_event_allowed(envelope, self.supported_events)

    def log(
        self,
        envelope: dict[str, Any],
        status: str,
        *,
        detail: str | None = None,
        error: str | None = None,
    ) -> None:
        logger.info(
            json.dumps(
                {
                    "worker": self.__class__.__name__,
                    "queue": self.queue_name,
                    "status": status,
                    "event_id": envelope.get("event_id"),
                    "event_name": envelope.get("event_name"),
                    "tenant_id": envelope.get("tenant_id"),
                    "correlation_id": envelope.get("correlation_id"),
                    "detail": detail,
                    "error": error,
                },
                ensure_ascii=False,
            )
        )

    async def process(self, raw: bytes) -> bool:
        envelope: dict[str, Any] = {}
        try:
            envelope = json.loads(raw)
            self.validate(envelope)
            await self.handle(envelope)
            self.log(envelope, "success")
            return True
        except EnvelopeError as exc:
            logger.warning(
                json.dumps({"worker": self.__class__.__name__, "status": "rejected", "error": str(exc)})
            )
            return False
        except json.JSONDecodeError as exc:
            logger.error(
                json.dumps({"worker": self.__class__.__name__, "status": "invalid_json", "error": str(exc)})
            )
            return False
        except Exception as exc:  # noqa: BLE001
            self.log(envelope, "error", error=str(exc))
            return False
