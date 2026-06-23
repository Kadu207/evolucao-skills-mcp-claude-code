# 02 — Arquitetura

## Diagrama

```
Frontend → API (apps/api) → RabbitMQ → workers/ → PostgreSQL + Redis
                                              → Object Storage → CDN
```

## Componentes

| Componente | Tecnologia |
|------------|------------|
| API | FastAPI, Python 3.11+ |
| Banco | PostgreSQL 16 |
| Cache | Redis 7 |
| Filas | RabbitMQ 3 |
| Proxy | Traefik 3 |
| Governança IA | inova-runtime (repo pai, NATS) |

## Auth

JWT + RBAC por tenant

## Eventos

Padrão `entidade.acao`, payload em `templates/event-payload.json`
