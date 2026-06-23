# Plot Twist — decisão arquitetural

Usar MCP `inova-runtime-mcp-local` quando runtime do repo pai estiver up:

1. `runtime_health`
2. `score_decision` com a decisão
3. Se score ≥ 10: `request_plot_twist` → `get_plot_twist_result`

Fallback: skill `plot-twist` no repo pai ou análise in-chat.

Ver `../Evolução de Skills e MCP/.cursor/commands/plot-twist.md`
