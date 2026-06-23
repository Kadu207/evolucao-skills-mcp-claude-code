# Fonte Única Operacional — Pipeline v4.0

## Objetivo

Governança unificada: monólito v4.0 + ecossistema Skills/MCP + divisão Cursor/Claude Code.

## Ordem de leitura

1. [docs/pipeline-overview.md](docs/pipeline-overview.md)
2. [docs/handoff-cursor-claude.md](docs/handoff-cursor-claude.md)
3. [docs/INTEGRACAO-GAP-ANALYSIS.md](docs/INTEGRACAO-GAP-ANALYSIS.md)
4. [AGENTS.md](AGENTS.md) — construção (Cursor)
5. [CLAUDE.md](CLAUDE.md) — validação (Claude Code)
6. [specs/00-product.md](specs/00-product.md) … [specs/09-deployment.md](specs/09-deployment.md)
7. Repo pai: `../Evolução de Skills e MCP/CATALOGO-SKILLS-E-MCPS-CURSOR.md`

## Fluxo oficial

```
Cursor (100% build) → Handoff checklist → Claude Code (refine/test/validate) → CI merge
```

## Divisão de ferramentas

| Ferramenta | Papel |
|------------|-------|
| **Cursor** | Spec Kit, /specs/, apps/, workers/, infra, CI, legal, docs |
| **Claude Code** | Refinar, refatorar, testar, corrigir, plot-twist, critique, relatório |

## Status

- Fase: Implementação pipeline v4.0 unificado
- Runtime governança: reutilizar `../Evolução de Skills e MCP/inova-runtime/` quando disponível
