---
name: inova-test-runner
description: >
  Executa pytest, corrige falhas e adiciona testes faltantes para regras críticas e multi-tenant.
  Use na validação Claude Code pós-handoff.
disable-model-invocation: true
---

# Test Runner (Claude Code)

```bash
cd apps/api && pip install -r requirements.txt && pytest ../../tests -v
```

Corrigir falhas até verde ou documentar bloqueios em `reports/validation-report.md`.

Cobrir: health, event publish, tenant isolation, workers idempotência.
