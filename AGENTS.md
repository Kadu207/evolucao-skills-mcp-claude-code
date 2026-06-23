# AGENTS.md — Papéis de Construção (Cursor)

Orquestrador de implementação. **Cursor entrega 100%**; validação final é Claude Code ([CLAUDE.md](CLAUDE.md)).

## Pipeline

```
Product → Spec Kit → /specs/ → TDD → Implement → Handoff
```

## Matriz de papéis

| Papel | Skill Cursor | Quando usar |
|-------|--------------|-------------|
| Product Owner | `project-intake-and-solution-mapper` | Nova demanda, escopo |
| Business Rules | `inova-sdd-spec-driven` | Regras, critérios aceite |
| Architect | `inova-pipeline-orchestrator` | Decisões estruturais |
| Database | `inova-database-decision` | Escolha PG, tenant, cache |
| Multi-tenant | `inova-multi-tenant-saas` | tenant_id, RLS, isolamento |
| Event Driven | `inova-event-driven-architecture` | Eventos, payloads |
| Workers | `inova-worker-orchestration` | Filas, DLQ, workers |
| RabbitMQ | `inova-rabbitmq-workers` | Filas, retry |
| Redis | `inova-redis-cache` | Cache, sessão, rate limit |
| Backend | `inova-implement-feature` | APIs, serviços |
| TDD | `inova-tdd-development` | Testes com código |
| DevOps | `inova-docker-deployment` | Docker, compose |
| CDN/Storage | `inova-cdn-object-storage` | R2, signed URLs |
| LGPD | `inova-lgpd-security` | Privacidade, auditoria |
| CI/CD | `inova-github-gitlab-flow` | GitHub + GitLab |
| Spec Kit | `inova-speckit-bridge` | .specify/ vs /specs/ |

## Subagents Cursor

- `explore` — mapear codebase
- `shell` — docker, testes, CI
- `generalPurpose` — tarefas multi-step

## Regras

1. Ler `/specs/` antes de codar
2. Não parar em stubs — entregar funcional
3. Não executar critique final — handoff para Claude Code
4. Reutilizar skills do repo pai quando listadas em `docs/INTEGRACAO-GAP-ANALYSIS.md`

## Prompt inicial

> Leia AGENTS.md e skill inova-pipeline-orchestrator. Implemente 100%: Spec Kit, /specs/, apps, workers, infra, CI, legal. Complete o handoff checklist em docs/handoff-cursor-claude.md.
