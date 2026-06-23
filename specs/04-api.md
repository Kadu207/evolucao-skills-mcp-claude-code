# 04 — API

## Base

- Prefixo: `/api/v1`
- Header: `Authorization: Bearer {jwt}`
- Header tenant (admin): `X-Tenant-Id` quando aplicável

## Endpoints core

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | /health | Health check |
| POST | /auth/login | Autenticação |
| GET | /tenants/me | Tenant atual |
| POST | /events/publish | Publicar evento (interno) |

## Contratos

OpenAPI em `apps/api/openapi.yaml` (gerado)

## Erros

JSON: `{ "error": code, "message": "...", "correlation_id": "..." }`
