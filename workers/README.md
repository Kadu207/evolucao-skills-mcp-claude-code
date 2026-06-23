# Workers de Negócio — Inova Platform

Processamento assíncrono via RabbitMQ. Cada worker tem fila dedicada, DLQ, validação de envelope e eventos permitidos.

## Estrutura

```
workers/
  _base/
    envelope.py      # validação contrato evento
    worker_base.py   # classe base + logs JSON
    registry.py      # 11 workers registrados
  {nome}_worker/
    main.py          # implementação
```

## Workers (11)

| Worker | Fila | Eventos exemplo |
|--------|------|-----------------|
| email | queue.email | email.requested |
| whatsapp | queue.whatsapp | whatsapp.requested |
| notification | queue.notification | notification.requested |
| billing | queue.billing | invoice.created, invoice.paid |
| payment | queue.payment | payment.received |
| ocr | queue.ocr | ocr.requested |
| ai | queue.ai | ai.analysis.requested |
| report | queue.report | report.requested |
| audit | queue.audit | audit.created, lgpd.access |
| integration | queue.integration | integration.webhook |
| backup | queue.backup | backup.scheduled |

## Contrato de envelope

Ver `templates/event-payload.json`. Campos obrigatórios: `event_id`, `event_name`, `tenant_id`, `correlation_id`, `payload`.

## Testes locais

```powershell
.\scripts\setup-dev.ps1
.\scripts\verify-local.ps1
```

## Integração RabbitMQ

Os workers validam e processam envelopes; a conexão aio-pika com filas será ligada na fase de deploy (consumer loop em `workers/_base/consumer.py` — próxima iteração se necessário).

## Idempotência

Registrar `event_id` em `processed_events` (PostgreSQL) antes de efeitos colaterais — hook documentado em specs/06-workers-events.md.
