# Constitution — Inova Pipeline v4.0

## Princípios

1. **Spec First** — nenhum código sem spec aprovada
2. **Event Driven** — assíncrono via RabbitMQ quando não bloquear UX
3. **Multi-tenant** — `tenant_id` obrigatório
4. **LGPD by design** — privacidade desde o design
5. **Cursor builds 100%** — Claude Code valida
6. **Escala incremental** — Fase 1 antes de NATS/K8s

## Stack

PostgreSQL, Redis, RabbitMQ, FastAPI, Docker

## Governança

Decisões score ≥ 10: plot-twist via repo pai `inova-runtime`
