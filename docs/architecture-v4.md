# Architecture v4.0 — Resumo

Consolidado de §26 monólito (sem duplicar repo pai runtime).

## Princípios

Spec First · Event Driven · tenant_id · LGPD · escala por fases

## Stack Fase 1

PostgreSQL, Redis, RabbitMQ, FastAPI, Docker

## Governança IA (repo pai)

`inova-runtime`: score → plot-twist → critics → decision-engine (NATS)

## Business stack (este repo)

`apps/api` + `workers/` + `infra/docker-compose.yml`

## Fases escala

1. MVP — PG + Redis + RabbitMQ  
2. PgBouncer + read replica + R2/CDN  
3. NATS + Redis cluster + OpenSearch  
4. K8s + ClickHouse  
