---
name: inova-final-validator
description: >
  Executa checklist final §20 e gera reports/validation-report.md com status aprovado ou reprovado.
  Use como último passo da validação Claude Code.
disable-model-invocation: true
---

# Final Validator

## Checklist

- Regra negócio validada
- Testes aprovados
- Lint OK
- LGPD documentada
- Segurança (sem secrets)
- Rollback definido
- Handoff 100%

## Saída

`reports/validation-report.md` com severidades e recomendação merge
