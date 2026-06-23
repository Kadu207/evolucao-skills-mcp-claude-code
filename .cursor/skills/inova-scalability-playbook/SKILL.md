---
name: inova-scalability-playbook
description: >
  Aplica playbook de escala por fases evitando complexidade prematura.
  Use ao diagnosticar gargalos ou planejar evolução de infraestrutura.
disable-model-invocation: true
---

# Scalability Playbook

## Ordem

1. queries + índices  
2. PgBouncer  
3. Redis cache  
4. read replicas  
5. separar workers  
6. CDN/Object Storage  
7. NATS cluster / Redis cluster  
8. Kubernetes  

## Fase 1 MVP

PostgreSQL, Redis, RabbitMQ, Docker — suficiente para lançamento

## Sinais gargalo

CPU banco, filas acumulando, dashboards lentos, timeouts API

Fase 4 (K8s, ClickHouse): ver `reference.md`
