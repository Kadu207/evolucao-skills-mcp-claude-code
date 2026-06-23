---
name: inova-database-scaling
description: >
  Escala leituras PostgreSQL com índices, pooling, cache Redis e read replicas.
  Use quando dashboards ou queries impactam transações.
disable-model-invocation: true
---

# Database Scaling

## Ordem

índices (tenant_id, FKs) → EXPLAIN ANALYZE → PgBouncer → Redis cache → read replicas

## Cache

TTL, invalidação por evento, escopo tenant, métricas hit/miss

## Read replica

atenção lag replicação — não usar leitura imediata pós-escrita

Ver também `inova-scalability-playbook`
