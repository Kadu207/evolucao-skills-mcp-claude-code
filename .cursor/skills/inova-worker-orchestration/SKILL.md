---
name: inova-worker-orchestration
description: >
  Define workers de negócio, filas, concorrência, health checks e circuit breakers.
  Use ao planejar ou implementar workers/ do ecossistema Inova.
disable-model-invocation: true
---

# Worker Orchestration

## Workers oficiais

email, whatsapp, notification, billing, payment, ocr, ai, report, audit, integration, backup

## Cada worker

Dockerfile ou target, health check, fila, retry, DLQ, idempotência, logs, concorrência configurável

## Circuit breaker

Serviços externos: SMTP, WhatsApp, OCR, OpenRouter, gateways pagamento

## Checklist

Ver `templates/worker-spec.md`
