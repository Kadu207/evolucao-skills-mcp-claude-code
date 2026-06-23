---
name: inova-sdd-spec-driven
description: >
  Desenvolve software orientado por especificação, regras de negócio e critérios de aceite antes do código.
  Use ao escrever specs, validar requisitos ou impedir implementação sem critério de aceite.
disable-model-invocation: true
---

# SDD Spec-Driven

## Fluxo

1. Entender problema
2. Criar/atualizar spec (Spec Kit ou `/specs/`)
3. Critérios de aceite explícitos
4. Impacto multi-tenant e LGPD
5. Testes obrigatórios listados
6. Só então implementar

## Template funcionalidade

Ver `specs/templates/feature-spec.md`

## Obrigatório por feature

descrição, regra negócio, entrada, saída, permissões, tenant, LGPD, eventos, workers, testes, aceite, rollback
