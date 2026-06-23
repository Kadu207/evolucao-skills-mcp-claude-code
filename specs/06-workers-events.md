# 06 — Workers e Eventos

## Workers

email, whatsapp, notification, billing, payment, ocr, ai, report, audit, integration, backup

## Eventos padrão

```
tenant.created, user.created, email.requested, whatsapp.requested,
invoice.created, invoice.paid, payment.received,
ocr.requested, ocr.completed, ai.analysis.requested,
report.generated, audit.created, backup.scheduled, integration.webhook
```

## Implementação

`workers/_base/` (envelope, worker_base, registry) + 11 workers — ver `workers/README.md`
