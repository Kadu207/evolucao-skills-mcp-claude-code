---
name: inova-pipeline-orchestrator
description: >
  Orquestra construção end-to-end Inova v4.0 no Cursor: Spec Kit, /specs/, TDD, apps, workers, infra.
  Use ao iniciar feature, projeto novo ou implementação completa antes do handoff ao Claude Code.
disable-model-invocation: true
---

# Inova Pipeline Orchestrator (Build)

## Fluxo Cursor 100%

1. Ler `AGENTS.md` e `/specs/`
2. Spec Kit: constitution → specify → plan → tasks
3. Atualizar `/specs/` se cross-cutting
4. TDD: testes + implementação em `apps/`, `workers/`
5. Infra: `infra/docker-compose.yml`, CI
6. Preencher `docs/handoff-cursor-claude.md`
7. **Não** rodar critique final — handoff Claude Code

## Skills por fase

| Fase | Skill |
|------|-------|
| Intake | `inova-speckit-bridge` |
| Domínio | `inova-sdd-spec-driven`, `inova-tdd-development` |
| Dados | `inova-database-decision`, `inova-multi-tenant-saas` |
| Async | `inova-event-driven-architecture`, `inova-rabbitmq-workers` |
| Deploy | `inova-docker-deployment` |

## Governança (repo pai)

Para score ≥ 10 em decisões irreversíveis, após handoff usar `inova-orchestrator` + MCP do repo pai.
