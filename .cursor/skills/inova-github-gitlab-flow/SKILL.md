---
name: inova-github-gitlab-flow
description: >
  Configura CI/CD dual GitHub e GitLab com lint, test, security e docker build.
  Use ao criar workflows ou integrar plugin GitLab do Cursor.
disable-model-invocation: true
---

# GitHub + GitLab Flow

## GitHub Actions

`.github/workflows/` — test, lint, security, docker-build

## GitLab

`.gitlab-ci.yml` — stages lint, test, security, build, deploy

## Plugin Cursor GitLab

MCP `gitlab`, skill `gitlab-ci-author`, commands create-issue, pipeline-status

## Regras

merge só com CI verde; secrets no host CI; produção com aprovação manual
