# Pipeline Overview — Inova v4.0

## Objetivo

Pacote unificado Cursor (build) + Claude Code (QA) para SaaS multi-tenant Inova.

## Documentos chave

| Doc | Uso |
|-----|-----|
| [FONTE-UNICA-OPERACIONAL.md](../FONTE-UNICA-OPERACIONAL.md) | Governança |
| [AGENTS.md](../AGENTS.md) | Cursor construção |
| [CLAUDE.md](../CLAUDE.md) | Claude validação |
| [handoff-cursor-claude.md](./handoff-cursor-claude.md) | Entrega |
| [INTEGRACAO-GAP-ANALYSIS.md](./INTEGRACAO-GAP-ANALYSIS.md) | Gaps vs repo pai |
| [inova-pipeline-v4-monolith.md](./inova-pipeline-v4-monolith.md) | Referência completa |

## Fluxo

```
Spec Kit + /specs/ → apps + workers + infra → Handoff → Claude QA → CI
```

## Repo pai

Reutilizar: `inova-orchestrator`, `plot-twist`, `critique-layer`, `inova-runtime`, MCPs.

Path: `../Evolução de Skills e MCP/`
