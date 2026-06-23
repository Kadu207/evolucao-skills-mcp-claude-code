---
name: inova-multi-tenant-saas
description: >
  Implementa isolamento multi-tenant com tenant_id, RLS, testes de isolamento e auditoria por tenant.
  Use em schema, queries, APIs e workers SaaS.
disable-model-invocation: true
---

# Multi-Tenant SaaS

## MVP (recomendado)

PostgreSQL com `tenant_id` em todas tabelas de negócio + índice + testes isolamento

## Obrigatório

- `tenant_id` em queries (nunca confiar só no client)
- validação permissões
- auditoria por tenant
- RLS quando possível

## Evolução

schema por tenant (médio) → banco por tenant (enterprise) — ver `inova-database-decision`
