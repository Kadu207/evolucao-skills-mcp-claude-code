# 07 — Testes e TDD

## Obrigatório

Features críticas: testes antes ou com implementação.

## Suite

- `apps/api/tests/` — unit + integration API
- `workers/tests/` — consumers, idempotência
- `tests/test_multitenant.py` — isolamento tenant

## CI

GitHub Actions: pytest, lint (ruff), security

## Cobertura mínima

Regras de negócio, permissões, tenant isolation, event publish
