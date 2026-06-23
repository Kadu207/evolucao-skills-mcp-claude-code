# Pré-requisitos locais — Inova Pipeline v4.0

## Python (obrigatório para testes)

O erro `pip não é reconhecido` indica que Python não está no PATH ou o **alias da Microsoft Store** está interceptando `python`.

### Instalação

1. Baixe Python 3.11+ em https://www.python.org/downloads/
2. Na instalação, marque **Add python.exe to PATH**
3. Desative aliases: *Configurações → Aplicativos → Aliases de execução do aplicativo* → desligue `python.exe` e `python3.exe`

### Verificar

```powershell
py --version
# ou
python --version
```

### Setup do projeto

```powershell
.\scripts\setup-dev.ps1
.\scripts\verify-local.ps1
```

## Docker (opcional para stack completa)

O erro `dockerDesktopLinuxEngine` significa que **Docker Desktop não está rodando**.

1. Instale Docker Desktop para Windows
2. Inicie o Docker Desktop e aguarde "Engine running"
3. Então:

```powershell
cd infra
docker compose up -d --build
```

## Sem Docker

API e workers podem ser validados só com pytest (não precisa de Docker para testes unitários).
