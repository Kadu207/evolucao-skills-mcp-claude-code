---
name: inova-lgpd-security
description: >
  Aplica LGPD by design, auditoria, minimização de dados e controles de acesso.
  Use em features com dados pessoais, logs ou políticas de retenção.
disable-model-invocation: true
---

# LGPD e Segurança

## By design

consentimento, controle acesso, logs auditoria, minimização, criptografia, retenção, exclusão, segregação tenant

## Documentos

`legal/politica-de-privacidade.md`, `legal/dpa-lgpd.md`, `specs/08-lgpd-security.md`

## Proibições

commitar .env, tokens, PII em logs, cache sensível sem política

## OWASP

validação entrada, SQL injection, XSS, authn/authz (JWT + RBAC)
