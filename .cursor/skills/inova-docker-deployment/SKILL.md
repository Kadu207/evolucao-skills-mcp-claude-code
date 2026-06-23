---
name: inova-docker-deployment
description: >
  Configura Docker, docker-compose e healthchecks para stack business e workers.
  Use ao subir infra local ou preparar deploy staging/produção.
disable-model-invocation: true
---

# Docker Deployment

## Stack business (`infra/docker-compose.yml`)

postgres, redis, rabbitmq, traefik, api, workers

## Regras

- volumes persistentes PG/Redis/RabbitMQ
- healthcheck em todos serviços
- um container por worker em produção
- `.env` fora do repo — usar `.env.example`

## Comandos

```bash
cd infra && docker compose up -d --build
```

Runtime governança (opcional): repo pai `inova-runtime/docker-compose.runtime.yml`
