# Inova AI Dev Pipeline Enterprise v4.0 — Pacote Completo

Documento único consolidado para implementação no Claude Code e Cursor.

Inclui estrutura de projeto, agentes, skills, MCPs, Spec Kit, SDD, TDD, workers, Redis, RabbitMQ, PostgreSQL, multi-tenant, escala, CDN, Object Storage, LGPD, GitHub/GitLab, Docker, OpenRouter, DeepSeek, arquitetura corporativa, Critique Layer, Plot Twist e Decision Engine.

---

## Índice

- README
- 01 — Estrutura Geral
- 02 — Claude Code Setup
- 03 — Cursor Setup
- 04 — Agentes
- 05 — Skills
- 06 — MCPs
- 07 — Spec Kit e SDD
- 08 — TDD e Validação
- 09 — Workers e Mensageria
- 10 — Redis e RabbitMQ
- 11 — Banco e Multi-tenant
- 12 — Escala de Banco e Cache
- 13 — LGPD, Termos e Privacidade
- 14 — Governança e Boas Práticas
- 15 — GitHub/GitLab CI/CD
- 16 — Docker e OpenDocker
- 17 — OpenRouter e DeepSeek
- 18 — Templates
- 19 — Prompts Prontos
- 20 — Checklist
- 21 — CDN e Object Storage
- 22 — Event Driven Architecture
- 23 — Worker Orchestration
- 24 — Database Decision Engine
- 25 — Scalability Playbook
- 26 — Inova Enterprise Reference Architecture
- 27 — AI Agent Governance Framework

---



---

<!-- BEGIN README.md -->

# Inova AI Dev Pipeline — Claude Code + Cursor

Este pacote contém uma estrutura implementável para uso no Claude Code e no Cursor, com foco em desenvolvimento orientado por especificação, agentes, workers, mensageria, Redis, RabbitMQ, TDD, SDD, governança, LGPD, multi-tenant, banco de dados e CI/CD.

## Objetivo

Criar uma base reutilizável para projetos como:

- Inova Finance AI
- Inova Gastro
- Excellence Dental
- Dental Lab
- Inova Health Platform Core
- Sistemas SaaS multi-tenant
- Sistemas com agentes, IA, workers e mensageria

## Estrutura dos arquivos

```txt
01-estrutura-geral.md
02-claude-code-setup.md
03-cursor-setup.md
04-agentes.md
05-skills.md
06-mcps.md
07-spec-kit-sdd.md
08-tdd-validacao.md
09-workers-mensageria.md
10-redis-rabbitmq.md
11-banco-multitenant.md
12-escala-banco-cache.md
13-lgpd-termos-privacidade.md
14-governanca-boas-praticas.md
15-github-gitlab-cicd.md
16-docker-opendocker.md
17-openrouter-deepseek.md
18-templates-arquivos.md
19-prompts-prontos.md
20-checklist-implementacao.md
```

## Recomendação inicial

Para iniciar com segurança e sem complexidade excessiva:

```txt
PostgreSQL + Redis + RabbitMQ + Docker + GitHub Actions + Claude Code + Cursor
```

## Evolução recomendada

```txt
V3.3: Redis, RabbitMQ, workers, TDD, SDD, Spec Kit, LGPD, Docker, CI/CD.
V4.0: NATS, Redis Cluster, read replicas, critique layer, decision engine, cost critic, performance critic e knowledge graph.
```

<!-- END README.md -->


---

<!-- BEGIN 01-estrutura-geral.md -->

# 01 — Estrutura Geral do Projeto

## Estrutura recomendada

```txt
projeto/
├── CLAUDE.md
├── .claude/
│   ├── agents/
│   ├── skills/
│   ├── commands/
│   ├── hooks/
│   └── mcp.json
├── .cursor/
│   ├── rules/
│   └── commands/
├── specs/
│   ├── 00-product.md
│   ├── 01-business-rules.md
│   ├── 02-architecture.md
│   ├── 03-database.md
│   ├── 04-api.md
│   ├── 05-frontend.md
│   ├── 06-workers-events.md
│   ├── 07-tests-tdd.md
│   ├── 08-lgpd-security.md
│   └── 09-deployment.md
├── legal/
│   ├── termos-de-uso.md
│   ├── politica-de-privacidade.md
│   ├── politica-de-cookies.md
│   ├── dpa-lgpd.md
│   └── registro-tratamento-dados.md
├── workers/
├── apps/
├── packages/
├── infra/
├── docker-compose.yml
├── .github/workflows/
└── .gitlab-ci.yml
```

## Princípio principal

Nenhum código deve ser implementado antes da criação ou atualização dos arquivos de especificação em `/specs`.

## Pipeline macro

```txt
Produto → Regras de Negócio → Spec Kit/SDD → Arquitetura → TDD → Implementação → Testes → Correção → Segurança/LGPD → Deploy → Validação Final
```

## Stack base recomendada

```txt
Frontend: Next.js ou React
Backend: FastAPI, NestJS ou Node.js
Banco: PostgreSQL
Cache: Redis
Mensageria: RabbitMQ
Workers: serviços separados em Docker
CI/CD: GitHub Actions e/ou GitLab CI
Deploy: Docker, Traefik, VPS ou Cloud
IA: Claude Code, Cursor, OpenRouter, DeepSeek
```

<!-- END 01-estrutura-geral.md -->


---

<!-- BEGIN 02-claude-code-setup.md -->

# 02 — Setup do Claude Code

## Instalação

```bash
npm install -g @anthropic-ai/claude-code
claude --version
```

## Inicialização no projeto

```bash
cd /caminho/do/projeto
claude
/init
```

## Arquivo CLAUDE.md

Criar na raiz:

```md
# CLAUDE.md

Você é o orquestrador técnico deste projeto.

Antes de implementar código:

1. Leia todos os arquivos em /specs.
2. Valide regras de negócio.
3. Valide arquitetura.
4. Valide banco de dados.
5. Valide multi-tenant.
6. Valide LGPD.
7. Valide workers e mensageria.
8. Crie ou atualize testes TDD.
9. Implemente em pequenos passos.
10. Rode lint, testes e validações.
11. Gere relatório final.

Nunca exponha .env, tokens, chaves privadas ou dados sensíveis.
```

## Estrutura Claude

```txt
.claude/
├── agents/
├── skills/
├── commands/
├── hooks/
└── mcp.json
```

## Comando inicial recomendado

```txt
Leia o CLAUDE.md, as specs, agents e skills deste projeto. Antes de implementar qualquer código, valide regras de negócio, arquitetura, banco de dados, multi-tenant, LGPD, workers, mensageria, TDD, lint, boas práticas, governança e estratégia de escala. Gere ou atualize os arquivos em /specs antes da implementação.
```

<!-- END 02-claude-code-setup.md -->


---

<!-- BEGIN 03-cursor-setup.md -->

# 03 — Setup do Cursor

## Estrutura Cursor

```txt
.cursor/
├── rules/
│   ├── 00-global-rules.mdc
│   ├── 01-business-rules.mdc
│   ├── 02-architecture.mdc
│   ├── 03-tdd.mdc
│   ├── 04-lgpd-security.mdc
│   ├── 05-workers-events.mdc
│   └── 06-database-multitenant.mdc
└── commands/
    ├── validate-project.md
    ├── create-spec.md
    ├── run-tests.md
    └── final-review.md
```

## Regra global Cursor

```md
# 00-global-rules.mdc

Sempre siga SDD, TDD e validação de regras de negócio.

Antes de gerar código:

- verificar /specs
- verificar regras de negócio
- verificar impacto multi-tenant
- verificar LGPD
- verificar testes
- verificar migrations
- verificar logs e auditoria

Nunca gerar código sem considerar:

- segurança
- performance
- governança
- rollback
- documentação
```

## Uso conjunto Cursor + Claude Code

Use o Cursor para edição assistida e refatoração visual.
Use o Claude Code para orquestração, execução de comandos, revisão de repositório, criação de specs e validação final.

Fluxo recomendado:

```txt
Cursor cria/edita código
Claude Code valida, testa, corrige e documenta
GitHub/GitLab versiona e executa CI/CD
```

<!-- END 03-cursor-setup.md -->


---

<!-- BEGIN 04-agentes.md -->

# 04 — Agentes Recomendados

## Agentes principais

Criar em `.claude/agents/`:

```txt
product-owner.md
business-rules-analyst.md
software-architect.md
backend-developer.md
frontend-developer.md
database-engineer.md
multi-tenant-architect.md
worker-engineer.md
message-queue-architect.md
redis-architect.md
event-driven-architect.md
tdd-engineer.md
qa-tester.md
bug-fixer.md
code-validator.md
linter-agent.md
best-practices-agent.md
governance-agent.md
security-lgpd-auditor.md
devops-docker-engineer.md
github-gitlab-integrator.md
final-validator.md
```

## Grupo de revisão independente

```txt
review-security.md
review-performance.md
review-business-rule.md
review-tests.md
review-deployment.md
review-cost.md
review-database.md
review-lgpd.md
```

## Responsabilidades

### code-validator

Valida se o código atende:

- requisitos
- regras de negócio
- arquitetura
- testes
- segurança
- multi-tenant
- boas práticas

### linter-agent

Responsável por:

- lint
- formatação
- padronização
- imports
- nomes de variáveis
- consistência de código

### business-rules-agent

Responsável por:

- validar regra de negócio
- identificar exceções
- apontar requisitos incompletos
- impedir implementação sem critério de aceite

### governance-agent

Responsável por:

- checklist antes de merge
- rastreabilidade
- documentação
- compliance
- rollback
- logs
- auditoria

### database-decision-agent

Responsável por decidir banco com base em:

- volume de dados
- necessidade de transação
- relatórios
- multi-tenant
- joins
- custo
- backup
- replicação
- manutenção

### scaling-database-agent

Responsável por decidir entre:

- índices
- connection pooling
- read replicas
- cache
- separação de leitura/escrita

<!-- END 04-agentes.md -->


---

<!-- BEGIN 05-skills.md -->

# 05 — Skills do Claude Code

Criar em `.claude/skills/`.

## Skills recomendadas

```txt
sdd-spec-driven/
tdd-development/
event-driven-architecture/
redis-cache-memory/
rabbitmq-workers/
lgpd-security/
multi-tenant-saas/
database-scaling/
github-gitlab-flow/
docker-deployment/
deepseek-openrouter/
code-review-validation/
governance-quality/
```

## Modelo de SKILL.md

```md
---
name: sdd-spec-driven
description: Use esta skill para desenvolver software orientado por especificações, regras de negócio e critérios de aceite.
---

Sempre siga:

1. Entender o problema.
2. Criar ou atualizar /specs.
3. Definir critérios de aceite.
4. Validar arquitetura.
5. Criar testes antes do código.
6. Implementar.
7. Rodar validações.
8. Gerar relatório final.
```

## Skill — RabbitMQ Workers

```md
---
name: rabbitmq-workers
description: Use esta skill para criar workers, filas, retries, DLQ e arquitetura assíncrona com RabbitMQ.
---

Obrigatório:

- definir evento
- definir producer
- definir consumer
- definir retry
- definir dead letter queue
- definir idempotência
- definir logs
- definir auditoria
- definir monitoramento
```

## Skill — Redis Cache Memory

```md
---
name: redis-cache-memory
description: Use esta skill para cache, sessões, rate limit, locks, memória temporária e dashboards em tempo real.
---

Obrigatório:

- definir chave por tenant
- definir TTL
- definir política de invalidação
- evitar cache de dados sensíveis sem necessidade
- registrar uso no documento de arquitetura
```

<!-- END 05-skills.md -->


---

<!-- BEGIN 06-mcps.md -->

# 06 — MCPs Recomendados

## MCPs principais

```txt
filesystem MCP
git MCP
github MCP
gitlab MCP
postgres MCP
redis MCP
docker MCP
browser/playwright MCP
memory MCP
context7 MCP
sequential-thinking MCP
n8n MCP
```

## Uso recomendado

### filesystem MCP

Acesso controlado aos arquivos do projeto.

### git MCP

Operações locais com versionamento.

### github/gitlab MCP

Issues, pull requests, pipelines e code review.

### postgres MCP

Consultas controladas em banco de desenvolvimento.

Nunca usar em banco de produção sem permissão explícita.

### redis MCP

Análise de chaves, cache, sessões e filas simples.

### docker MCP

Build, execução de containers e validação de serviços.

### browser/playwright MCP

Testes E2E, navegação e validação visual.

### memory MCP

Memória permanente de decisões técnicas do projeto.

## Regra de segurança

Nunca permitir MCP acessar:

- `.env`
- chaves SSH
- tokens
- banco de produção
- dados reais de clientes
- documentos sensíveis sem autorização

<!-- END 06-mcps.md -->


---

<!-- BEGIN 07-spec-kit-sdd.md -->

# 07 — Spec Kit e SDD

## Objetivo

Desenvolver software guiado por especificação antes do código.

## Estrutura de specs por projeto

```txt
specs/{projeto}/
├── 00-visao-produto.md
├── 01-regras-negocio.md
├── 02-personas-usuarios.md
├── 03-casos-uso.md
├── 04-arquitetura.md
├── 05-banco-dados.md
├── 06-api.md
├── 07-frontend.md
├── 08-workers-eventos.md
├── 09-testes-tdd.md
├── 10-lgpd-seguranca.md
├── 11-deploy.md
└── 12-validacao-final.md
```

## Critérios obrigatórios

Toda funcionalidade deve ter:

- descrição
- regra de negócio
- entrada
- saída
- permissões
- impacto multi-tenant
- impacto LGPD
- evento gerado, se houver
- worker envolvido, se houver
- testes obrigatórios
- critério de aceite

## Fluxo SDD

```txt
Spec → Plano Técnico → Testes → Implementação → Validação → Documentação
```

<!-- END 07-spec-kit-sdd.md -->


---

<!-- BEGIN 08-tdd-validacao.md -->

# 08 — TDD e Validação

## Regra principal

Nenhuma funcionalidade crítica deve ser entregue sem testes.

## Tipos de teste

```txt
unitários
integração
contrato de API
E2E
segurança
multi-tenant
workers
mensageria
cache
performance básica
```

## Pipeline TDD

```txt
1. Criar spec
2. Criar teste falhando
3. Implementar menor código possível
4. Passar teste
5. Refatorar
6. Rodar lint
7. Rodar validação final
```

## Checklist de validação

- O teste cobre a regra de negócio?
- O teste cobre multi-tenant?
- O teste cobre permissão?
- O teste cobre erro esperado?
- O teste cobre evento ou worker?
- O teste cobre auditoria?

<!-- END 08-tdd-validacao.md -->


---

<!-- BEGIN 09-workers-mensageria.md -->

# 09 — Workers e Mensageria

## Conceito

Workers são processos separados responsáveis por executar tarefas assíncronas.
Mensageria com filas permite desacoplar o backend principal dos processamentos pesados.

## Quando usar workers

Usar workers para:

- envio de e-mails
- envio de WhatsApp
- OCR
- IA
- geração de relatórios
- processamento financeiro
- conciliação
- cobrança
- notificações
- auditoria
- integrações externas
- backups

## Estrutura recomendada

```txt
workers/
├── email-worker/
├── whatsapp-worker/
├── notification-worker/
├── billing-worker/
├── payment-worker/
├── ocr-worker/
├── ai-worker/
├── report-worker/
├── audit-worker/
├── integration-worker/
└── backup-worker/
```

## Eventos padrão

```txt
tenant.created
tenant.updated
user.created
user.updated
invoice.created
invoice.paid
payment.received
email.received
whatsapp.received
ocr.requested
ocr.completed
ai.analysis.requested
ai.analysis.completed
report.generated
audit.created
backup.started
backup.finished
```

## Regras obrigatórias

Todo worker deve ter:

- fila definida
- evento definido
- retry
- dead letter queue
- idempotência
- logs
- auditoria
- monitoramento
- tratamento de erro
- isolamento por tenant

<!-- END 09-workers-mensageria.md -->


---

<!-- BEGIN 10-redis-rabbitmq.md -->

# 10 — Redis e RabbitMQ

## Redis

Redis deve ser usado para:

- cache
- sessões
- rate limiting
- locks distribuídos
- pub/sub simples
- estado temporário
- memória de agentes
- memória de conversas
- dashboards em tempo real
- cache de queries pesadas

## Cuidados com Redis

- usar prefixo por tenant
- definir TTL
- não armazenar dados sensíveis sem necessidade
- definir política de invalidação
- monitorar uso de memória

## Exemplo de chave Redis

```txt
tenant:{tenant_id}:dashboard:financeiro
user:{user_id}:session
rate_limit:{tenant_id}:{user_id}
cache:{tenant_id}:reports:monthly
```

## RabbitMQ

RabbitMQ deve ser usado para:

- filas robustas
- workers
- retry
- dead letter queue
- processamento assíncrono
- integrações entre serviços
- eventos de negócio

## Fluxo exemplo

```txt
Backend Core
    ↓ publica evento
RabbitMQ
    ↓ distribui
Workers
    ↓ processam
Banco/Redis/Serviços externos
```

## Filas recomendadas

```txt
queue.email
queue.whatsapp
queue.notification
queue.billing
queue.payment
queue.ocr
queue.ai
queue.report
queue.audit
queue.integration
queue.backup
```

## DLQ recomendadas

```txt
dlq.email
dlq.whatsapp
dlq.billing
dlq.payment
dlq.ocr
dlq.ai
dlq.report
dlq.integration
```

<!-- END 10-redis-rabbitmq.md -->


---

<!-- BEGIN 11-banco-multitenant.md -->

# 11 — Banco de Dados e Multi-Tenant

## Banco padrão recomendado

Para SaaS transacional, usar PostgreSQL.

## Bancos por necessidade

```txt
PostgreSQL: sistema principal, transações, SaaS, relatórios operacionais
Redis: cache, sessão, rate limit, memória temporária
RabbitMQ: filas e mensageria
ClickHouse: analytics e BI de alto volume
OpenSearch/Meilisearch: busca textual e logs pesquisáveis
MongoDB: documentos flexíveis, somente se houver necessidade real
```

## Multi-tenant — Opção A: tenant_id no mesmo banco

Recomendado para MVP e SaaS inicial.

Obrigatório:

- tenant_id em todas as tabelas de negócio
- índices por tenant_id
- testes de isolamento
- validação de permissões
- auditoria por tenant
- Row Level Security quando possível

## Multi-tenant — Opção B: schema por tenant

Recomendado para SaaS médio com maior isolamento.

Vantagens:

- isolamento melhor
- backup parcial mais simples
- organização por cliente

Desvantagens:

- operação mais complexa
- migrations mais cuidadosas

## Multi-tenant — Opção C: banco por tenant

Recomendado para clientes enterprise.

Vantagens:

- isolamento máximo
- contratos específicos
- compliance forte

Desvantagens:

- custo maior
- operação mais complexa
- deploy e migrations mais difíceis

## Recomendação inicial

Começar com:

```txt
PostgreSQL com tenant_id + Redis + RabbitMQ
```

Evoluir depois para schema por tenant ou banco por tenant somente quando houver justificativa comercial, técnica ou regulatória.

<!-- END 11-banco-multitenant.md -->


---

<!-- BEGIN 12-escala-banco-cache.md -->

# 12 — Escala de Banco, Cache e Leituras

## Ordem recomendada de evolução

```txt
1. Índices corretos
2. Query optimization
3. Connection pooling
4. Cache Redis
5. Read replicas
6. Separação analytics
7. Sharding ou banco por tenant
```

## Índices + connection pooling

Usar primeiro em quase todos os projetos.

Aplicar:

- índice em tenant_id
- índice em foreign keys
- índices compostos para filtros frequentes
- índices para status, data e tenant
- PgBouncer para PostgreSQL
- EXPLAIN ANALYZE em queries críticas

## Read replicas

Usar quando:

- leitura cresce muito
- dashboards impactam produção
- relatórios pesados competem com transações
- API tem muito mais leitura que escrita

Cuidados:

- replica pode ter atraso
- não usar replica para leitura imediata após escrita
- separar queries críticas de queries analíticas

## Cache Redis

Usar para:

- hotspots
- dashboards
- consultas repetidas
- queries com muitos joins
- agregações caras
- cardápios
- agendas
- relatórios recorrentes

## Estratégia de cache

Obrigatório definir:

- chave
- TTL
- invalidação
- escopo por tenant
- fallback em caso de falha
- métricas de hit/miss

## Analytics

Para relatórios muito pesados, considerar:

```txt
PostgreSQL operacional + ClickHouse analytics
```

<!-- END 12-escala-banco-cache.md -->


---

<!-- BEGIN 13-lgpd-termos-privacidade.md -->

# 13 — LGPD, Termos de Uso e Privacidade

## Pasta legal

```txt
legal/
├── termos-de-uso.md
├── politica-de-privacidade.md
├── politica-de-cookies.md
├── dpa-lgpd.md
└── registro-tratamento-dados.md
```

## Itens obrigatórios na política de privacidade

- dados coletados
- finalidade do tratamento
- base legal
- tempo de retenção
- compartilhamento com terceiros
- suboperadores
- cookies
- logs
- direitos do titular
- canal de contato
- exclusão ou anonimização
- segurança dos dados

## Itens obrigatórios nos termos de uso

- definição do serviço
- responsabilidades do usuário
- responsabilidades da empresa
- limites de uso
- disponibilidade
- propriedade intelectual
- suspensão ou cancelamento
- suporte
- pagamento, se aplicável
- foro ou resolução de conflitos

## LGPD by design

Todo projeto deve implementar:

- consentimento quando necessário
- controle de acesso
- logs de auditoria
- minimização de dados
- criptografia quando aplicável
- política de retenção
- exclusão/anomização
- segregação por tenant
- rastreabilidade de acesso

<!-- END 13-lgpd-termos-privacidade.md -->


---

<!-- BEGIN 14-governanca-boas-praticas.md -->

# 14 — Governança e Boas Práticas

## Validação antes de merge

Obrigatório validar:

- regra de negócio atendida
- testes criados
- lint sem erro
- segurança básica
- LGPD
- logs
- auditoria
- documentação
- migrations
- rollback
- custo operacional
- impacto multi-tenant

## Boas práticas

- commits pequenos
- branch por feature
- pull request obrigatório
- code review obrigatório
- migrations versionadas
- logs estruturados
- tratamento de erros
- variáveis em .env
- secrets fora do repositório
- testes automatizados
- documentação atualizada

## Proibições

- commitar .env
- expor tokens
- acessar produção sem autorização
- apagar dados sem backup
- gerar código sem spec
- pular testes críticos
- misturar dados entre tenants

<!-- END 14-governanca-boas-praticas.md -->


---

<!-- BEGIN 15-github-gitlab-cicd.md -->

# 15 — GitHub, GitLab e CI/CD

## GitHub Actions

Estrutura:

```txt
.github/workflows/
├── test.yml
├── lint.yml
├── security.yml
├── docker-build.yml
├── deploy.yml
└── claude-review.yml
```

## Pipeline recomendado

```txt
lint → tests → security scan → docker build → deploy staging → validation → deploy production
```

## GitLab CI

Arquivo `.gitlab-ci.yml`:

```yaml
stages:
  - lint
  - test
  - security
  - build
  - deploy
```

## Regras

- todo merge deve passar no CI
- produção exige aprovação manual
- deploy deve ter rollback
- secrets devem ficar no GitHub/GitLab Secrets
- nunca colocar credenciais no repositório

<!-- END 15-github-gitlab-cicd.md -->


---

<!-- BEGIN 16-docker-opendocker.md -->

# 16 — Docker e OpenDocker

## Estrutura Docker

```txt
infra/docker/
├── backend.Dockerfile
├── frontend.Dockerfile
├── worker.Dockerfile
└── nginx-traefik/
```

## docker-compose base

Serviços recomendados:

```txt
frontend
backend
postgres
redis
rabbitmq
worker-email
worker-ai
worker-report
worker-audit
traefik
```

## Regras

- cada worker deve rodar em container separado
- Redis e RabbitMQ devem ter volumes persistentes quando necessário
- PostgreSQL deve ter backup automatizado
- usar healthcheck
- separar ambiente dev, staging e produção

## OpenDocker

Usar ambiente isolado para:

- testes
- execução de agentes
- validação de código
- simulação de deploy
- integração com modelos externos

<!-- END 16-docker-opendocker.md -->


---

<!-- BEGIN 17-openrouter-deepseek.md -->

# 17 — OpenRouter e DeepSeek

## Uso recomendado

```txt
Claude Code: orquestração, arquitetura, revisão e execução local
Cursor: edição assistida e produtividade
OpenRouter: gateway para modelos externos
DeepSeek: apoio em código, refatoração e correção
```

## Cuidados

Nunca enviar para modelos externos:

- .env
- tokens
- chaves privadas
- dados reais de clientes
- documentos sensíveis
- banco de produção
- dados pessoais sem anonimização

## Fluxo seguro

```txt
Spec anonimizada → Modelo externo → Sugestão técnica → Claude/Cursor revisam → Testes → Commit
```

<!-- END 17-openrouter-deepseek.md -->


---

<!-- BEGIN 18-templates-arquivos.md -->

# 18 — Templates de Arquivos

## Template de spec de funcionalidade

```md
# Funcionalidade: NOME

## Objetivo

## Regra de negócio

## Usuários envolvidos

## Entrada

## Saída

## Permissões

## Impacto multi-tenant

## Impacto LGPD

## Eventos gerados

## Workers envolvidos

## Banco de dados

## Testes obrigatórios

## Critérios de aceite

## Riscos

## Rollback
```

## Template de worker

```md
# Worker: NOME

## Responsabilidade

## Fila consumida

## Evento de entrada

## Evento de saída

## Retry

## Dead Letter Queue

## Idempotência

## Logs

## Auditoria

## Segurança

## Testes
```

## Template de decisão de banco

```md
# Decisão de Banco de Dados

## Contexto

## Volume esperado

## Modelo de dados

## Transações

## Relatórios

## Multi-tenant

## Opções avaliadas

## Banco escolhido

## Justificativa

## Riscos

## Estratégia de escala
```

<!-- END 18-templates-arquivos.md -->


---

<!-- BEGIN 19-prompts-prontos.md -->

# 19 — Prompts Prontos

## Prompt inicial Claude Code

```txt
Leia o CLAUDE.md, as skills, agents e specs deste projeto. Antes de implementar qualquer código, valide regras de negócio, arquitetura, banco de dados, multi-tenant, LGPD, workers, mensageria, testes TDD, lint, boas práticas, governança e estratégia de escala de leitura. Gere ou atualize os arquivos em /specs antes da implementação. Depois implemente em pequenos commits, rode testes, corrija falhas e gere relatório final de validação.
```

## Prompt para criar spec

```txt
Crie a especificação completa desta funcionalidade em /specs, incluindo regra de negócio, critérios de aceite, impacto multi-tenant, LGPD, banco de dados, eventos, workers, testes TDD, riscos e rollback. Não implemente código ainda.
```

## Prompt para validar código

```txt
Valide o código alterado considerando regras de negócio, lint, testes, segurança, LGPD, multi-tenant, performance, banco de dados, workers, mensageria e governança. Liste erros, riscos e correções obrigatórias antes do merge.
```

## Prompt para banco de dados

```txt
Analise qual é o melhor banco de dados para este projeto considerando SaaS, multi-tenant, volume, relatórios, joins, cache, read replicas, custo, backup, manutenção e evolução futura. Gere a decisão técnica em /specs/database-decision.md.
```

## Prompt para workers

```txt
Desenhe a arquitetura de workers e mensageria para este projeto usando RabbitMQ e Redis quando apropriado. Defina eventos, filas, retry, DLQ, idempotência, logs, auditoria, segurança e testes.
```

<!-- END 19-prompts-prontos.md -->


---

<!-- BEGIN 20-checklist-implementacao.md -->

# 20 — Checklist de Implementação

## Antes de iniciar

- [ ] CLAUDE.md criado
- [ ] .claude/agents criado
- [ ] .claude/skills criado
- [ ] .cursor/rules criado
- [ ] /specs criado
- [ ] /legal criado
- [ ] Docker configurado
- [ ] GitHub/GitLab configurado

## Arquitetura

- [ ] banco definido
- [ ] multi-tenant definido
- [ ] Redis definido
- [ ] RabbitMQ definido
- [ ] workers definidos
- [ ] eventos definidos
- [ ] cache definido
- [ ] estratégia de escala definida

## Qualidade

- [ ] TDD definido
- [ ] lint configurado
- [ ] testes unitários
- [ ] testes de integração
- [ ] testes de workers
- [ ] testes multi-tenant
- [ ] validação LGPD
- [ ] validação de segurança

## Governança

- [ ] termos de uso
- [ ] política de privacidade
- [ ] política de cookies
- [ ] registro de tratamento de dados
- [ ] logs de auditoria
- [ ] rollback
- [ ] documentação final

## Deploy

- [ ] ambiente dev
- [ ] ambiente staging
- [ ] ambiente produção
- [ ] CI/CD
- [ ] backup
- [ ] monitoramento
- [ ] healthcheck

<!-- END 20-checklist-implementacao.md -->


---

# 21 — CDN, Object Storage e Estratégia de Arquivos

## Objetivo

Definir critérios técnicos para utilização de CDN, Object Storage, banco de dados, cache e políticas de armazenamento em todos os projetos do ecossistema Inova.

## Arquitetura oficial

```txt
Frontend
    ↓
API Gateway
    ↓
Backend Core
    ↓
PostgreSQL
    ↓
Object Storage
    ↓
CDN
```

## CDN não substitui banco de dados

CDN é uma rede de distribuição de conteúdo. Ela deve ser usada para entregar arquivos estáticos ou semi-estáticos com mais velocidade, segurança e menor carga no servidor principal.

Use CDN para:

- imagens;
- PDFs;
- anexos;
- vídeos;
- arquivos públicos;
- arquivos de download;
- assets do frontend;
- logos;
- documentos gerados;
- manuais;
- comprovantes;
- arquivos de laudos.

Não use CDN para:

- dados transacionais;
- regras de negócio;
- dados financeiros vivos;
- prontuário estruturado;
- informações que precisam de query SQL;
- dados que exigem atualização imediata.

## Estratégia por projeto

### Inova Gastro

Utilizar CDN para:

- imagens dos produtos;
- cardápio digital;
- banners;
- logos dos restaurantes;
- imagens de categorias;
- comprovantes públicos quando aplicável;
- PDFs de relatórios públicos ou administrativos.

### Inova Finance AI

Utilizar Object Storage + CDN privada para:

- boletos escaneados;
- notas fiscais;
- comprovantes;
- PDFs de cobrança;
- relatórios financeiros;
- anexos de e-mail.

Obrigatório:

- URL assinada;
- expiração de link;
- auditoria;
- isolamento por tenant;
- LGPD.

### Excellence Dental / Dental Lab

Utilizar Object Storage + CDN privada para:

- imagens clínicas não estruturadas;
- PDFs de orçamento;
- documentos do paciente;
- arquivos de laboratório;
- laudos e documentos gerados;
- arquivos STL e arquivos laboratoriais.

Obrigatório:

- URL assinada;
- criptografia;
- auditoria;
- controle por tenant;
- política de retenção.

### Inova Health Platform Core

Utilizar com alto rigor de segurança para:

- laudos em PDF;
- anexos clínicos;
- imagens médicas;
- documentos gerados;
- exames.

Obrigatório:

- URL assinada;
- controle de acesso;
- expiração de link;
- criptografia;
- auditoria;
- política LGPD;
- classificação de sensibilidade.

## Metadados no banco

Nunca salvar arquivos grandes diretamente no PostgreSQL.

Salvar no banco apenas metadados:

```txt
id
tenant_id
user_id
file_name
file_type
mime_type
file_size
storage_provider
storage_bucket
storage_path
cdn_url
is_private
checksum
expires_at
created_at
updated_at
deleted_at
```

## Object Storage recomendado

Prioridade 1:

- Cloudflare R2.

Prioridade 2:

- MinIO.

Prioridade 3:

- Backblaze B2.

Prioridade 4:

- Wasabi.

## CDN pública x privada

### CDN pública

Usar para:

- imagens públicas;
- assets do site;
- logos;
- cardápios públicos;
- landing pages;
- manuais públicos.

Cabeçalhos recomendados:

```txt
Cache-Control: public, max-age=31536000, immutable
```

### CDN privada

Usar para:

- documentos financeiros;
- boletos;
- notas fiscais;
- laudos;
- imagens clínicas;
- documentos de clientes;
- contratos;
- arquivos internos.

Obrigatório:

- signed URLs;
- expiração de link;
- autenticação;
- logs de acesso;
- criptografia;
- controle por tenant.

Cabeçalhos recomendados para dados sensíveis:

```txt
Cache-Control: private, no-store
```

## Decisão técnica

### Usar banco de dados

Quando o dado precisa de:

- consulta;
- filtro;
- relacionamento;
- auditoria transacional;
- update frequente;
- consistência forte.

### Usar Redis

Quando precisa de:

- cache rápido;
- sessão;
- fila simples;
- lock;
- rate limit;
- estado temporário.

### Usar Object Storage

Quando precisa guardar:

- arquivos;
- imagens;
- PDFs;
- anexos;
- documentos;
- mídia.

### Usar CDN

Quando precisa entregar:

- arquivos públicos com velocidade;
- imagens otimizadas;
- downloads;
- conteúdo estático;
- arquivos com alta leitura.

## Agente especializado

Criar agente:

```txt
cdn-storage-architect-agent
```

Responsabilidades:

- decidir quando usar CDN;
- decidir quando usar Object Storage;
- validar se arquivo pode ser público;
- validar LGPD;
- definir política de cache;
- definir signed URLs;
- definir estratégia por tenant;
- definir metadados no banco;
- evitar arquivos grandes no banco;
- validar custo operacional.

## Checklist CDN/Object Storage

- [ ] O arquivo é público ou privado?
- [ ] Existe dado sensível?
- [ ] Precisa de URL assinada?
- [ ] Precisa de expiração?
- [ ] O tenant está isolado?
- [ ] O banco salva apenas metadados?
- [ ] Existe política de exclusão?
- [ ] Existe auditoria de acesso?
- [ ] Existe criptografia?
- [ ] Existe backup?
- [ ] Existe controle de cache?
- [ ] Existe política LGPD?

---

# 22 — Event Driven Architecture

## Objetivo

Definir a arquitetura orientada a eventos para os projetos Inova, separando responsabilidades entre Backend Core, mensageria, workers, cache, auditoria e integrações.

## Conceito

Arquitetura Event Driven é uma forma de projetar sistemas onde uma ação importante gera um evento, e outros componentes reagem a esse evento de forma desacoplada.

Exemplo:

```txt
invoice.created
    ↓
Billing Worker
Notification Worker
Audit Worker
AI Analysis Worker
```

## Quando usar eventos

Usar eventos para tudo que não precisa bloquear a resposta imediata ao usuário:

- envio de e-mail;
- envio de WhatsApp;
- geração de PDF;
- OCR;
- análise com IA;
- relatórios;
- auditoria;
- webhooks;
- sincronizações externas;
- backup;
- notificações;
- cobrança;
- atualização de dashboards.

## Quando não usar eventos

Evitar eventos quando:

- a operação exige resposta síncrona imediata;
- a regra de negócio precisa confirmar transação na mesma requisição;
- o sistema ainda não possui idempotência;
- não existe estratégia de retry;
- não existe observabilidade mínima.

## RabbitMQ vs Redis Streams vs NATS vs Kafka

### RabbitMQ

Usar quando:

- precisa de filas tradicionais;
- precisa de retries;
- precisa de DLQ;
- precisa de roteamento por exchange;
- precisa de garantia operacional simples;
- quer maturidade e previsibilidade.

Recomendado para fase v3.3 e início da v4.0.

### Redis Streams

Usar quando:

- já existe Redis no projeto;
- a fila é simples;
- precisa de baixa latência;
- volume é moderado;
- quer reduzir infraestrutura.

Evitar como broker principal enterprise quando a rastreabilidade, governança e roteamento forem complexos.

### NATS / NATS JetStream

Usar quando:

- precisa de event driven mais avançado;
- precisa de baixa latência;
- precisa de pub/sub robusto;
- precisa de stream persistente com JetStream;
- quer evolução para arquitetura distribuída.

Recomendado como evolução v4.0 Enterprise.

### Kafka / Redpanda

Usar quando:

- volume de eventos é muito alto;
- precisa de streaming de dados;
- precisa de analytics em tempo real;
- precisa de replay massivo;
- precisa integrar Data Lake ou ClickHouse.

Evitar no MVP por complexidade operacional.

## Padrões obrigatórios

### Event naming

Usar padrão:

```txt
entidade.acao
```

Exemplos:

```txt
tenant.created
user.created
invoice.generated
invoice.paid
payment.received
document.uploaded
ocr.requested
ocr.completed
ai.analysis.requested
ai.analysis.completed
report.generated
audit.log.created
```

### Event payload

Todo evento deve ter:

```json
{
  "event_id": "uuid",
  "event_name": "invoice.generated",
  "event_version": "1.0",
  "tenant_id": "uuid",
  "correlation_id": "uuid",
  "causation_id": "uuid",
  "created_at": "iso-date",
  "producer": "billing-service",
  "payload": {}
}
```

### Idempotência

Todo worker deve conseguir processar o mesmo evento mais de uma vez sem gerar duplicidade.

Obrigatório:

- event_id único;
- tabela de eventos processados;
- chave idempotente por operação;
- logs de processamento.

### Retry Strategy

Definir:

- número máximo de tentativas;
- intervalo progressivo;
- backoff exponencial;
- envio para DLQ após falha final.

### DLQ — Dead Letter Queue

Usar DLQ para eventos que falharam após todas as tentativas.

A DLQ deve permitir:

- auditoria;
- reprocessamento manual;
- classificação de erro;
- alerta para equipe técnica.

## Observabilidade

Todo fluxo event driven deve registrar:

- event_id;
- tenant_id;
- correlation_id;
- worker responsável;
- tempo de processamento;
- status;
- erro, se houver.

## Agente especializado

Criar agente:

```txt
event-driven-architect-agent
```

Responsabilidades:

- escolher broker;
- definir eventos;
- validar payload;
- validar retries;
- validar DLQ;
- validar idempotência;
- validar observabilidade;
- definir evolução para NATS/Kafka quando necessário.

---

# 23 — Worker Orchestration

## Objetivo

Definir o padrão de criação, execução, monitoramento e governança de workers nos projetos Inova.

## Conceito

Workers são processos separados responsáveis por executar tarefas assíncronas, evitando sobrecarregar a API principal.

Arquitetura:

```txt
API Backend
    ↓
Message Broker
    ↓
Workers
```

## Workers oficiais

```txt
/workers
  /email-worker
  /whatsapp-worker
  /billing-worker
  /payment-worker
  /ocr-worker
  /ai-worker
  /report-worker
  /audit-worker
  /backup-worker
  /notification-worker
  /integration-worker
  /analytics-worker
```

## Responsabilidades

### Email Worker

- envio de e-mails;
- templates;
- retries;
- registro de entrega.

### WhatsApp Worker

- envio de mensagens;
- integração com Chatwoot/N8N;
- registro de status.

### Billing Worker

- geração de cobranças;
- boletos;
- recorrência;
- inadimplência.

### Payment Worker

- conciliação;
- webhooks;
- baixa automática;
- atualização financeira.

### OCR Worker

- leitura de boletos;
- leitura de notas fiscais;
- extração de dados;
- validação preliminar.

### AI Worker

- análise com IA;
- classificação;
- sugestões;
- sumarização;
- validação assistida.

### Report Worker

- geração de PDFs;
- exportação CSV/XLSX;
- relatórios agendados.

### Audit Worker

- logs de auditoria;
- eventos LGPD;
- rastreabilidade por tenant.

### Integration Worker

- integrações externas;
- webhooks;
- sincronização com sistemas terceiros.

## Execução

Cada worker deve ter:

- Dockerfile próprio ou target específico;
- health check;
- logs estruturados;
- fila específica;
- controle de concorrência;
- estratégia de retry;
- DLQ;
- idempotência.

## Escalabilidade horizontal

Workers podem escalar de forma independente:

```txt
email-worker: 2 réplicas
ocr-worker: 1 réplica
ai-worker: 3 réplicas
report-worker: 1 réplica
audit-worker: 1 réplica
```

## Health Check

Cada worker deve expor ou registrar:

- status ativo;
- conexão com broker;
- conexão com banco;
- última mensagem processada;
- fila consumida;
- erros recentes.

## Circuit Breaker

Usar circuit breaker quando um worker depende de serviço externo:

- OpenRouter;
- DeepSeek;
- gateway de pagamento;
- e-mail SMTP;
- WhatsApp;
- OCR externo.

## Worker Orchestrator Agent

Criar agente:

```txt
worker-orchestrator-agent
```

Responsabilidades:

- definir workers necessários;
- definir filas;
- definir eventos;
- definir concorrência;
- validar retry;
- validar DLQ;
- validar custo;
- validar deploy;
- validar logs;
- validar escalabilidade.

## Checklist de worker

- [ ] Worker tem responsabilidade única?
- [ ] Existe fila dedicada?
- [ ] Existe retry?
- [ ] Existe DLQ?
- [ ] Existe idempotência?
- [ ] Existe log estruturado?
- [ ] Existe correlation_id?
- [ ] Existe health check?
- [ ] Existe controle de concorrência?
- [ ] Existe segurança para dados sensíveis?

---

# 24 — Database Decision Engine

## Objetivo

Definir um motor de decisão para escolha de banco de dados, estratégia multi-tenant, cache, busca, analytics e armazenamento de arquivos.

## Agente responsável

Criar agente:

```txt
database-decision-agent
```

## Entradas obrigatórias

O agente deve avaliar:

- tipo de produto;
- volume de dados;
- número esperado de tenants;
- criticidade dos dados;
- necessidade de consistência;
- quantidade de joins;
- necessidade de relatórios;
- necessidade de busca textual;
- necessidade de analytics;
- necessidade de arquivos;
- custo operacional;
- LGPD/compliance;
- backup;
- replicação;
- facilidade de manutenção.

## Decisão por cenário

| Cenário | Tecnologia recomendada |
|---|---|
| SaaS transacional | PostgreSQL |
| Multi-tenant inicial | PostgreSQL com tenant_id |
| Cache | Redis |
| Sessão | Redis |
| Filas simples | Redis/BullMQ |
| Mensageria robusta | RabbitMQ |
| Event streaming enterprise | NATS JetStream |
| Busca textual | OpenSearch ou Meilisearch |
| Analytics | ClickHouse |
| Arquivos | Object Storage |
| Entrega de arquivos | CDN |
| Documentos flexíveis | MongoDB apenas com justificativa |

## PostgreSQL como padrão

Usar PostgreSQL como banco principal para:

- Inova Finance AI;
- Inova Gastro;
- Excellence Dental;
- Dental Lab;
- Inova Health Platform Core.

Justificativa:

- consistência transacional;
- suporte relacional;
- integridade;
- índices avançados;
- JSONB quando necessário;
- extensões;
- replicação;
- maturidade;
- excelente custo-benefício.

## Multi-tenant

### Opção A — tenant_id no mesmo banco

Melhor para MVP e SaaS inicial.

Obrigatório:

- tenant_id em todas as tabelas;
- índice em tenant_id;
- validação automática em queries;
- testes de isolamento;
- auditoria por tenant.

### Opção B — schema por tenant

Melhor para SaaS médio com necessidade maior de isolamento.

Vantagens:

- isolamento lógico maior;
- backup parcial mais simples;
- menor risco de mistura acidental de dados.

Desvantagens:

- migrations mais complexas;
- operação mais cara;
- automação obrigatória.

### Opção C — banco por tenant

Melhor para clientes enterprise.

Vantagens:

- isolamento máximo;
- compliance forte;
- backup individual;
- customização por cliente.

Desvantagens:

- custo maior;
- operação maior;
- deploy e migrations mais complexas.

## Matriz de decisão

| Critério | tenant_id | schema por tenant | banco por tenant |
|---|---:|---:|---:|
| Custo inicial | Baixo | Médio | Alto |
| Isolamento | Médio | Alto | Máximo |
| Operação | Simples | Média | Complexa |
| Backup individual | Médio | Bom | Excelente |
| Compliance enterprise | Médio | Bom | Excelente |
| Recomendado para MVP | Sim | Não | Não |
| Recomendado para enterprise | Às vezes | Sim | Sim |

## Regra oficial Inova

- MVP e primeira versão: PostgreSQL com tenant_id.
- SaaS em crescimento: avaliar schema por tenant.
- Cliente enterprise: avaliar banco por tenant.

## Saída esperada do agente

O `database-decision-agent` deve gerar:

```txt
/reports/database-decision-report.md
```

Com:

- decisão recomendada;
- justificativa;
- riscos;
- custo;
- plano de migração;
- estratégia de backup;
- estratégia de escala;
- impacto LGPD;
- checklist de implementação.

---

# 25 — Scalability Playbook

## Objetivo

Definir o caminho de escalabilidade dos projetos Inova por fases, evitando complexidade prematura e permitindo evolução segura.

## Regra principal

Não adicionar complexidade antes de existir necessidade real.

Escalar nesta ordem:

1. corrigir queries;
2. criar índices;
3. connection pooling;
4. cache;
5. read replicas;
6. separar workers;
7. escalar broker;
8. CDN/Object Storage;
9. clusterização;
10. Kubernetes.

## Fase 1 — MVP robusto

Stack:

```txt
PostgreSQL
Redis
RabbitMQ
Docker
Traefik
GitHub Actions
```

Aplicar:

- índices básicos;
- tenant_id;
- Redis cache pontual;
- workers essenciais;
- backups;
- logs;
- CI/CD.

## Fase 2 — Crescimento inicial

Adicionar:

```txt
PgBouncer
Redis Cache estruturado
Read Replica inicial
Object Storage
CDN
```

Quando usar:

- dashboards começam a pesar;
- queries com joins aumentam;
- arquivos crescem;
- VPS começa a sobrecarregar;
- leitura aumenta mais que escrita.

## Fase 3 — SaaS em escala

Adicionar:

```txt
Redis Cluster
NATS JetStream
Read Replicas dedicadas
OpenSearch
ClickHouse
```

Quando usar:

- muitos eventos;
- alta concorrência;
- relatórios pesados;
- logs centralizados;
- analytics separado;
- necessidade de replay de eventos.

## Fase 4 — Enterprise

Adicionar:

```txt
Kubernetes
NATS JetStream em cluster
Redis Cluster
PostgreSQL HA
ClickHouse
OpenSearch
Observabilidade completa
```

Quando usar:

- múltiplos clientes enterprise;
- SLAs fortes;
- alta disponibilidade;
- deploys frequentes;
- operação multiambiente.

## Escalar leituras no banco

### 1. Índices + connection pooling

Usar primeiro em quase todos os projetos.

Aplicar:

- índices em foreign keys;
- índices em tenant_id;
- índices compostos para filtros frequentes;
- PgBouncer para PostgreSQL;
- EXPLAIN ANALYZE em queries lentas.

### 2. Read replicas

Usar quando:

- consultas de leitura crescem muito;
- dashboards e relatórios impactam produção;
- API tem leitura muito maior que escrita;
- existe separação clara entre leitura e escrita.

Atenção:

- existe atraso de replicação;
- não usar replica para fluxo que exige leitura imediata após escrita.

### 3. Cache

Usar para:

- hotspots;
- dashboards;
- queries com muitos joins;
- agregações caras;
- dados consultados muitas vezes e alterados poucas vezes.

Regras:

- Redis para cache de aplicação;
- TTL por tipo de dado;
- invalidação por evento;
- cache por tenant;
- nunca cachear dado sensível sem política clara.

## Sinais de gargalo

- CPU alta no banco;
- queries lentas;
- muitas conexões abertas;
- dashboards demorando;
- workers acumulando fila;
- timeout em APIs;
- aumento de custo sem ganho de performance.

## Agente especializado

Criar agente:

```txt
scalability-architect-agent
```

Responsabilidades:

- analisar gargalos;
- decidir próxima fase;
- evitar complexidade prematura;
- validar custos;
- validar observabilidade;
- definir plano de escala;
- revisar queries;
- propor cache;
- propor read replicas;
- propor CDN/Object Storage.

## Checklist de escala

- [ ] Query analisada com EXPLAIN?
- [ ] Índices revisados?
- [ ] Connection pooling habilitado?
- [ ] Cache tem TTL?
- [ ] Cache tem invalidação?
- [ ] Read replica é realmente necessária?
- [ ] Workers estão separados?
- [ ] Filas têm monitoramento?
- [ ] CDN está em arquivos públicos/seguros?
- [ ] Custo mensal foi estimado?

---

# 26 — Inova Enterprise Reference Architecture

# INOVA ENTERPRISE REFERENCE ARCHITECTURE v4.0

## Objetivo

Definir a arquitetura corporativa padrão para todos os sistemas do ecossistema Inova:

- Inova Finance AI;
- Inova Gastro;
- Excellence Dental;
- Dental Lab;
- Inova Health Platform Core;
- projetos futuros do Grupo Inova.

## Princípios arquiteturais

### 1. Spec First

Nenhuma linha de código deve ser criada antes da aprovação da especificação.

Fluxo obrigatório:

```txt
Business Rules
↓
Spec Kit
↓
SDD
↓
Arquitetura
↓
Banco
↓
TDD
↓
Implementação
```

### 2. Event Driven First

Toda funcionalidade que não exige resposta imediata deve ser orientada a eventos.

Exemplos:

- envio de e-mail;
- WhatsApp;
- OCR;
- IA;
- geração de relatórios;
- auditoria;
- integrações.

## Arquitetura oficial

```txt
Frontend
↓
API Gateway
↓
Backend Core
↓
RabbitMQ / NATS
↓
Workers
↓
PostgreSQL
↓
Redis
↓
Object Storage
↓
CDN
```

## Stack oficial

### Backend

- FastAPI;
- NestJS;
- NodeJS;
- Python.

### Frontend

- Next.js;
- React;
- Tailwind.

### Mobile

- React Native.

## Banco de dados

### Principal

PostgreSQL.

Responsável por:

- financeiro;
- ERP;
- CRM;
- odontologia;
- saúde;
- agenda;
- estoque.

### Cache

Redis.

Responsável por:

- cache;
- sessão;
- locks;
- rate limit;
- memória temporária.

### Mensageria

Fase inicial:

- RabbitMQ.

Fase Enterprise:

- NATS JetStream.

### Object Storage

Padrão:

- Cloudflare R2.

Alternativas:

- MinIO;
- Wasabi;
- Backblaze B2.

### CDN

Padrão:

- Cloudflare CDN.

## Multi-tenant

Estratégia oficial:

- `tenant_id` em todas as tabelas.

Obrigatório:

- auditoria;
- isolamento;
- logs;
- testes.

## Workers oficiais

- Email Worker;
- WhatsApp Worker;
- OCR Worker;
- AI Worker;
- Billing Worker;
- Report Worker;
- Notification Worker;
- Audit Worker;
- Integration Worker;
- Backup Worker.

## MCPs oficiais

```txt
filesystem
github
gitlab
postgres
docker
playwright
memory
context7
sequential-thinking
n8n
```

## Claude Code

Responsável por:

- arquitetura;
- geração de código;
- revisão;
- refatoração;
- validação.

## Cursor

Responsável por:

- implementação;
- navegação;
- produtividade;
- edição.

## OpenRouter

Responsável por:

- modelos externos.

## DeepSeek V4

Responsável por:

- geração auxiliar;
- revisão;
- comparação.

## Segurança

Obrigatório:

- JWT;
- RBAC;
- logs;
- auditoria;
- criptografia;
- LGPD.

## Observabilidade

Obrigatório:

- logs estruturados;
- métricas;
- tracing;
- health checks.

## Evolução futura

### Fase 1

```txt
PostgreSQL
Redis
RabbitMQ
```

### Fase 2

```txt
PgBouncer
Read Replica
```

### Fase 3

```txt
Redis Cluster
NATS
```

### Fase 4

```txt
Kubernetes
ClickHouse
OpenSearch
```

## Padrão oficial Inova

Todo novo projeto deve seguir esta arquitetura como baseline obrigatória.

---

# 27 — AI Agent Governance Framework

# AI AGENT GOVERNANCE FRAMEWORK v4.0

## Objetivo

Definir governança completa dos agentes utilizados no Claude Code, Cursor e Pipeline Inova.

## Camadas de governança

### Camada 1 — Business Layer

Responsável por:

- produto;
- regras de negócio;
- compliance.

### Camada 2 — Architecture Layer

Responsável por:

- arquitetura;
- banco;
- escalabilidade.

### Camada 3 — Implementation Layer

Responsável por:

- backend;
- frontend;
- workers.

### Camada 4 — Validation Layer

Responsável por:

- testes;
- revisão;
- auditoria.

## Agentes oficiais

### Product Owner Agent

Responsável por:

- requisitos;
- backlog;
- escopo.

### Business Rules Agent

Responsável por:

- regras de negócio;
- validação funcional.

### Software Architect Agent

Responsável por:

- arquitetura;
- decisões técnicas.

### Database Decision Agent

Responsável por:

- PostgreSQL;
- Redis;
- escalabilidade.

### Multi Tenant Architect

Responsável por:

- isolamento;
- tenancy.

### Event Driven Architect

Responsável por:

- RabbitMQ;
- NATS;
- eventos.

### Worker Orchestrator

Responsável por:

- workers;
- filas;
- retries.

### Backend Developer Agent

Responsável por:

- APIs;
- serviços.

### Frontend Developer Agent

Responsável por:

- UI;
- UX.

### TDD Agent

Responsável por:

- testes antes do código.

### QA Agent

Responsável por:

- validação.

### Code Validator Agent

Responsável por:

- qualidade.

### Linter Agent

Responsável por:

- padrões.

### Security Agent

Responsável por:

- OWASP;
- LGPD.

### Governance Agent

Responsável por:

- conformidade.

## Critique Layer

### Business Critic

Valida:

- regra de negócio.

### Security Critic

Valida:

- segurança.

### Performance Critic

Valida:

- performance.

### Cost Critic

Valida:

- custo operacional.

### Product Critic

Valida:

- aderência ao produto.

## Plot Twist Framework

### Plot Twist Agent

Questiona:

- solução;
- arquitetura;
- implementação.

Objetivo:

- encontrar falhas antes da produção.

### Plot Twist Squad

Grupo composto por:

- Business Critic;
- Security Critic;
- Performance Critic;
- Cost Critic;
- Product Critic.

## Decision Engine

Responsável por:

- tomar decisões arquiteturais.

Entradas:

- custo;
- escala;
- risco;
- segurança;
- prazo.

Saídas:

- recomendação técnica;
- justificativa;
- riscos;
- alternativa recusada;
- checklist de validação.

## Memória permanente

Fontes:

- `CLAUDE.md`;
- Knowledge Base;
- Project Memory;
- Redis Memory;
- Vector Memory futura.

## Fluxo oficial

```txt
Product Owner
↓
Business Rules
↓
Spec Kit
↓
SDD
↓
Architecture
↓
Database
↓
TDD
↓
Implementation
↓
Validation
↓
Critique Layer
↓
Plot Twist Squad
↓
Final Validator
```

## Critérios obrigatórios para aprovação

- regra de negócio validada;
- testes aprovados;
- lint aprovado;
- LGPD aprovada;
- segurança aprovada;
- documentação atualizada;
- rollback definido;
- observabilidade implementada.

## Governança de produção

Nenhum deploy pode ocorrer sem:

- validação automática;
- validação humana;
- relatório final.

## Objetivo final

Criar uma organização de agentes capaz de:

- construir;
- testar;
- corrigir;
- validar;
- auditar;
- escalar.

Tudo deve ser feito de forma previsível e governada para todos os projetos do ecossistema Inova.
