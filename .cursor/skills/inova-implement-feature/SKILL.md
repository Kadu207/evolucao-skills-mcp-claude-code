---
name: inova-implement-feature
description: >
  Implementa feature completa em apps/ e workers/ seguindo specs, TDD e regras multi-tenant.
  Use após plan/tasks aprovados no Spec Kit.
disable-model-invocation: true
---

# Implement Feature

## Passos

1. Confirmar spec + tasks
2. Migrations/schema se necessário (`tenant_id`)
3. API em `apps/api/`
4. Workers/eventos se assíncrono
5. Testes
6. Atualizar docs

## Padrões

- Eventos: `entidade.acao` + payload em `templates/event-payload.json`
- Publicar na fila RabbitMQ correspondente
- Logs estruturados JSON com `tenant_id`, `correlation_id`
