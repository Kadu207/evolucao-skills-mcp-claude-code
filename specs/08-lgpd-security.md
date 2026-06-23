# 08 — LGPD e Segurança

## Controles

- JWT + RBAC
- Auditoria em `audit_logs`
- Criptografia em trânsito (TLS) e repouso (storage)
- Minimização e retenção documentada em `legal/`

## Documentos legais

`legal/politica-de-privacidade.md`, `legal/dpa-lgpd.md`, etc.

## MCP / IA externa

Nunca enviar PII, .env ou produção para OpenRouter/DeepSeek sem anonimização

## Secrets

`.env.example` apenas — valores reais em CI secrets ou vault
