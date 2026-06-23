---
name: inova-event-driven-architecture
description: >
  Projeta arquitetura orientada a eventos com payloads padronizados, idempotência e observabilidade.
  Use ao definir eventos de negócio, integrações assíncronas ou evolução RabbitMQ/NATS.
disable-model-invocation: true
---

# Event Driven Architecture

## Naming

`entidade.acao` — ex: `invoice.paid`, `tenant.created`

## Payload obrigatório

`event_id`, `event_name`, `event_version`, `tenant_id`, `correlation_id`, `created_at`, `producer`, `payload`

Ver `templates/event-payload.json`

## Quando usar eventos

email, WhatsApp, OCR, IA, relatórios, auditoria, webhooks — tudo que não bloqueia resposta HTTP

## Broker

Fase 1: RabbitMQ. Fase 3: NATS JetStream. Ver `reference.md` para Kafka.
