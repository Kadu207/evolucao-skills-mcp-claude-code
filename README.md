# Inova AI Dev Pipeline v4.0 — Cursor + Claude Code

Pacote implementado: Spec Kit híbrido, skills domínio, API FastAPI, workers, infra Docker, handoff Claude Code.

## Início rápido (Windows)

**Guia completo:** [docs/INSTALACAO-PYTHON-WINDOWS.md](docs/INSTALACAO-PYTHON-WINDOWS.md)

**Atenção:** rode os comandos na **raiz** do projeto (`cd ..` se estiver em `infra\`).

```powershell
cd "C:\Projetos DEV\Evolução de Skills e MCP - Claude Code e Cursor"
.\setup.ps1
.\verify.ps1
cd infra; docker compose up -d --build   # requer Docker Desktop rodando
```

## Passos operacionais

1. Ler [FONTE-UNICA-OPERACIONAL.md](FONTE-UNICA-OPERACIONAL.md)
2. Cursor: [AGENTS.md](AGENTS.md) + skill `inova-pipeline-orchestrator`
3. Handoff: [docs/handoff-cursor-claude.md](docs/handoff-cursor-claude.md) → [CLAUDE.md](CLAUDE.md)
4. Consolidação repo pai: [docs/CONSOLIDACAO-REPO-PAI.md](docs/CONSOLIDACAO-REPO-PAI.md)

## Estrutura

```
.cursor/     rules + 17 skills domínio + mcp.json
.claude/     agents + skills QA
.specify/    Spec Kit
specs/       00–09
apps/api/    FastAPI
workers/     negócio
infra/       docker-compose
docs/        overview, handoff, gap analysis
```

## Repo pai (reutilizar)

`../Evolução de Skills e MCP/` — inova-orchestrator, plot-twist, critique-layer, inova-runtime, MCPs.

## Monólito referência

[inova-ai-dev-pipeline-enterprise-v4-completo.md](inova-ai-dev-pipeline-enterprise-v4-completo.md)
