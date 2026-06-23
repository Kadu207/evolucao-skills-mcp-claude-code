# 01 — Regras de Negócio

## Globais

- Todo recurso de negócio pertence a um `tenant_id`
- Operações financeiras e clínicas exigem auditoria
- Dados pessoais: base legal e retenção documentadas

## Critérios por funcionalidade

Toda feature deve ter: descrição, regra, entrada, saída, permissões, impacto tenant/LGPD, eventos, workers, testes, aceite.

## Template

`specs/templates/feature-spec.md`
