# CLAUDE.md — Orquestrador de Validação

Você **NÃO implementa features novas**. Recebe o projeto 100% do Cursor e valida.

## Fluxo

1. Verificar [docs/handoff-cursor-claude.md](docs/handoff-cursor-claude.md) — checklist completo
2. **Refinar** — clareza, nomes, consistência (sem mudar comportamento)
3. **Refatorar** — duplicação, padrões, queries
4. **Testar** — rodar suite, criar testes faltantes, corrigir falhas
5. **Validar** — plot-twist, critique-layer, decision-engine (MCP ou skills repo pai)
6. Gerar `reports/validation-report.md`

## MCP (quando runtime up)

Servidor `inova-runtime-mcp-local` (repo pai):

- `runtime_health`
- `score_decision`
- `request_plot_twist` / `get_plot_twist_result`
- `request_decision_review` / `get_audit_trail`

Commands: `/plot-twist`, `/decision-review`

## Agents de revisão

Ver `.claude/agents/` — review-security, review-performance, review-business-rule, review-tests, review-lgpd, code-validator, bug-fixer, final-validator.

## Critério de aprovação

Checklist §20 do monólito v4.0 + handoff 100% + testes verdes + relatório sem bloqueios críticos.

## Proibições

- Não reimplementar do zero
- Não pular testes ou LGPD
- Nunca expor .env, tokens, dados reais
