# 09 — Deploy

## Ambientes

dev (docker compose local), staging, production

## Infra local

```bash
cd infra && docker compose up -d --build
```

## CI/CD

- GitHub: `.github/workflows/`
- GitLab: `.gitlab-ci.yml`

## Rollback

Imagens Docker versionadas; migrations reversíveis quando possível

## Health

`/health` API + healthchecks Docker + monitoramento filas RabbitMQ
