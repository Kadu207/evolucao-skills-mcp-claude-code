---
name: inova-redis-cache
description: >
  Configura cache Redis, sessões, rate limit e locks com prefixo por tenant e TTL.
  Use ao otimizar leituras ou implementar cache de aplicação.
disable-model-invocation: true
---

# Redis Cache

## Usos

cache, sessão, rate limit, locks, estado temporário

## Obrigatório

- chave: `tenant:{id}:...` ou `cache:{tenant_id}:...`
- TTL definido
- política de invalidação
- não cachear PII sem política
- documentar em `specs/02-architecture.md`

## Exemplos chave

`tenant:{tenant_id}:dashboard:financeiro`, `rate_limit:{tenant_id}:{user_id}`
