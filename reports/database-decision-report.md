# Database Decision Report

**Projeto:** Inova Pipeline v4.0  
**Decisão:** PostgreSQL + tenant_id + Redis + RabbitMQ (Fase 1)

## Justificativa

SaaS transacional multi-tenant, consistência forte, custo-benefício, maturidade operacional.

## Riscos

- Crescimento tenants → avaliar schema por tenant (Fase 2)
- Relatórios pesados → read replica + ClickHouse (Fase 3)

## Estratégia escala

Ver skill `inova-scalability-playbook`
