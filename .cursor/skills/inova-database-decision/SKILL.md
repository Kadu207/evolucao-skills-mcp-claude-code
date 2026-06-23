---
name: inova-database-decision
description: >
  Gera decisão técnica de banco, multi-tenant, cache e analytics com matriz de cenários.
  Use ao escolher PostgreSQL, Redis, ClickHouse ou estratégia tenant.
disable-model-invocation: true
---

# Database Decision Engine

## Avaliar

volume, tenants, transações, joins, relatórios, LGPD, custo, backup, replicação

## Matriz rápida

| Cenário | Tecnologia |
|---------|------------|
| SaaS transacional | PostgreSQL + tenant_id |
| Cache/sessão | Redis |
| Filas robustas | RabbitMQ |
| Analytics volume | ClickHouse (Fase 3) |
| Arquivos | Object Storage R2 |

## Saída

`reports/database-decision-report.md` usando `templates/database-decision.md`

## Regra Inova

MVP: PostgreSQL tenant_id + Redis + RabbitMQ
