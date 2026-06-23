---
name: inova-cdn-object-storage
description: >
  Define estratégia CDN e Object Storage com signed URLs, metadados no banco e LGPD.
  Use ao armazenar arquivos, imagens, PDFs ou laudos clínicos.
disable-model-invocation: true
---

# CDN e Object Storage

## Regra

Nunca arquivos grandes no PostgreSQL — só metadados (`storage_path`, `checksum`, `tenant_id`)

## CDN pública

assets, logos, cardápios — `Cache-Control: public, max-age=31536000`

## CDN privada

financeiro, laudos, clínico — signed URLs, expiração, `Cache-Control: private, no-store`

## Storage

Prioridade: Cloudflare R2, MinIO (dev)
