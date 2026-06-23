# Handoff Cursor → Claude Code

## Quando usar

Cursor declarou implementação **100% completa**. Claude Code assume validação.

## Checklist Cursor (marcar todos)

- [x] `/specs/` 00–09 revisados e coerentes com código
- [x] `apps/api` responde `GET /health`
- [x] `workers/` — 11 workers + base (envelope, registry, testes)
- [x] `infra/docker-compose.yml` configurado
- [x] Testes em `tests/` escritos
- [x] `legal/` templates presentes
- [x] `.cursor/skills/` domínio criadas (17 skills)
- [x] `.specify/` Spec Kit inicializado
- [x] `pytest` verde (8 testes) — rodar `verify.cmd`
- [x] `docker compose up` OK (postgres, redis, rabbitmq, api healthy)

## Prompt Claude Code

```
O Cursor entregou 100%. Leia CLAUDE.md. Refine, refatore, rode pytest, corrija falhas.
Use /plot-twist e /decision-review se score ≥ 10. Gere reports/validation-report.md.
```

## O que Claude NÃO faz

- Não implementar features novas
- Não pular LGPD ou testes multi-tenant
