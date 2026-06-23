# Consolidação no Repo Pai

## Quando executar

Execute **somente após**:

1. `.\scripts\verify-local.ps1` passar (ou CI verde)
2. Handoff checklist em `docs/handoff-cursor-claude.md` marcado
3. Você **liberar permissão de escrita** no Cursor para:
   `C:\Projetos DEV\Evolução de Skills e MCP\`

## O que será copiado (sem duplicar governança existente)

| Origem (este repo) | Destino (repo pai) | Notas |
|--------------------|--------------------|-------|
| `specs/` | `specs/` | Novo no pai |
| `apps/` | `apps/` | Novo |
| `workers/` | `workers/` | Negócio (distinto de inova-runtime) |
| `infra/docker-compose.yml` | `infra/docker-compose.business.yml` | Não sobrescrever runtime |
| `.cursor/skills/inova-*` | `.cursor/skills/` | Merge, não substituir orchestrator |
| `.cursor/rules/07-09` | `.cursor/rules/` | Adicionar |
| `AGENTS.md`, `CLAUDE.md` | raiz pai | Merge manual se já existir |
| `.specify/` | `.specify/` | Scaffold Spec Kit |
| `docs/pipeline-*`, `handoff-*` | `docs/inova-pipeline/` | Subpasta |
| Monólito | `docs/inova-pipeline/v4-monolith.md` | Archive |

## O que NÃO será copiado (já existe no pai)

- `inova-orchestrator`, `plot-twist`, `critique-layer`, `decision-engine`
- `mcps/`, `inova-runtime/`
- Playbooks comerciais, template-operacional-multihost

## Como liberar permissão no Cursor

1. Abra o workspace **repo pai** (`Evolução de Skills e MCP`) no Cursor
2. Ou adicione ambas pastas ao `.code-workspace`
3. Diga ao agente: **"Execute consolidacao no repo pai com permissao liberada"**

## Script (dry-run primeiro)

```powershell
.\scripts\consolidate-to-parent-repo.ps1 -WhatIf
.\scripts\consolidate-to-parent-repo.ps1 -Apply
```

## Pós-consolidação

1. Atualizar `FONTE-UNICA-OPERACIONAL.md` do pai
2. Rodar CI do pai + `verify-local.ps1`
3. Subpasta pode ficar como archive ou ser removida após validação
