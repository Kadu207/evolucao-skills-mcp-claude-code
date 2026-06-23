---
name: inova-rabbitmq-workers
description: >
  Cria workers, filas, retries, DLQ e processamento assíncrono com RabbitMQ.
  Use ao implementar ou revisar workers em workers/ e filas queue.* / dlq.*.
disable-model-invocation: true
---

# RabbitMQ Workers

## Obrigatório

- evento definido (`entidade.acao`)
- producer / consumer
- retry + backoff exponencial
- dead letter queue (`dlq.{nome}`)
- idempotência (`event_id`)
- logs + auditoria
- isolamento `tenant_id`

## Filas oficiais

`queue.email`, `queue.whatsapp`, `queue.notification`, `queue.billing`, `queue.payment`, `queue.ocr`, `queue.ai`, `queue.report`, `queue.audit`, `queue.integration`, `queue.backup`

## Referência

`workers/_base/worker_base.py`, `templates/worker-spec.md`
