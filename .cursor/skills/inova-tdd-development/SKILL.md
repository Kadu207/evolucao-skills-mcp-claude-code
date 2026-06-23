---
name: inova-tdd-development
description: >
  Aplica TDD Red-Green-Refactor com cobertura de regras de negócio, multi-tenant e permissões.
  Use ao criar testes antes ou junto com implementação de features críticas.
disable-model-invocation: true
---

# TDD Development

## Pipeline

1. Spec aprovada
2. Teste falhando (Red)
3. Implementação mínima (Green)
4. Refatorar
5. Lint + CI

## Checklist teste

- Regra de negócio?
- Multi-tenant / isolamento?
- Permissão e erro esperado?
- Evento/worker se aplicável?
- Auditoria?

## Tipos

unitários, integração, contrato API, multi-tenant, workers, mensageria
