---
name: inova-speckit-bridge
description: >
  Define quando usar Spec Kit (.specify/) versus /specs/ estáveis. Use ao criar feature nova ou atualizar arquitetura cross-cutting.
disable-model-invocation: true
---

# Spec Kit Bridge (Híbrido)

## Spec Kit (`.specify/`)

- Feature nova: `.specify/features/{id}/` → spec, plan, tasks
- Workflow: constitution → specify → plan → tasks → implement

## `/specs/` (estável)

- `00-product.md` … `09-deployment.md` — visão produto, arquitetura, banco, LGPD, deploy
- Atualizar quando decisão afeta todo o sistema

## Regra

| Tipo | Destino |
|------|---------|
| Feature isolada | Spec Kit |
| Arquitetura, banco, LGPD global | `/specs/` |
| Ambos | Spec Kit para feature + patch em `/specs/` se necessário |

## Scripts

`.specify/scripts/ps/create-new-feature.ps1` — scaffold feature
