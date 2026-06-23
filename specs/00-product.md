# 00 — Visão de Produto

## Ecossistema Inova

Plataforma SaaS multi-tenant para: Finance AI, Gastro, Dental, Health e projetos futuros.

## Objetivo

Pipeline de desenvolvimento governado: Spec First → TDD → Implementação (Cursor) → Validação (Claude Code).

## Princípios

1. Spec antes de código
2. Event Driven para operações assíncronas
3. Multi-tenant com `tenant_id`
4. LGPD by design
5. Escala por fases (sem complexidade prematura)

## Stack Fase 1

PostgreSQL, Redis, RabbitMQ, FastAPI, Docker, GitHub/GitLab CI

## Referências

- Monólito: `docs/inova-pipeline-v4-monolith.md`
- Repo pai governança: `../Evolução de Skills e MCP/`
