# 03 — Banco de Dados

## Padrão

PostgreSQL com `tenant_id` em todas tabelas de negócio.

## Tabelas core

- `tenants` — id, name, plan, created_at
- `users` — id, tenant_id, email, role
- `processed_events` — event_id, tenant_id, worker, processed_at (idempotência)
- `audit_logs` — tenant_id, action, actor_id, metadata, created_at
- `files` — metadados Object Storage (ver specs CDN)

## Índices

- `tenant_id` em todas tabelas multi-tenant
- compostos para filtros frequentes (status, created_at)

## Decisão

Ver `reports/database-decision-report.md` e skill `inova-database-decision`
