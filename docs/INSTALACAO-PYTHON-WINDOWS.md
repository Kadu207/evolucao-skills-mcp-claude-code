# Instalação do Python no Windows — Passo a passo

Seu sistema hoje só tem o **alias da Microsoft Store** (`WindowsApps\python.exe`), que não é uma instalação real. Por isso `pip` e `pytest` falham.

---

## Passo 1 — Desativar aliases da Microsoft Store

1. Pressione `Win + I` (Configurações)
2. Vá em **Aplicativos** → **Configurações avançadas de aplicativo** → **Aliases de execução de aplicativo**
3. Desligue:
   - **Instalador de aplicativo** → `python.exe` → **Desativado**
   - **Instalador de aplicativo** → `python3.exe` → **Desativado**

Isso evita que o Windows abra a Store em vez do Python real.

---

## Passo 2 — Baixar Python 3.11 ou 3.12

1. Abra https://www.python.org/downloads/windows/
2. Baixe **Python 3.12.x** (ou 3.11.x) — **Windows installer (64-bit)**

---

## Passo 3 — Instalar com PATH

Na primeira tela do instalador:

1. Marque **Add python.exe to PATH** (parte inferior) — **obrigatório**
2. Clique **Install Now**
3. Aguarde e feche o instalador

Opcional (recomendado): em **Customize installation**, marque **pip** e **py launcher**.

---

## Passo 4 — Fechar e reabrir o terminal

Feche **todos** os terminais PowerShell e o Cursor (ou abra um terminal novo).

Isso recarrega o PATH.

---

## Passo 5 — Verificar instalação

Abra PowerShell e rode:

```powershell
python --version
```

Esperado: `Python 3.12.x` (ou 3.11.x)

```powershell
python -m pip --version
```

Esperado: linha com `pip 24.x` (ou similar)

Se `python` ainda falhar, tente reiniciar o Windows ou reinstalar marcando **Add to PATH**.

---

## Passo 6 — Setup do projeto (na RAIZ)

Se `.\setup.ps1` falhar com **execução de scripts desabilitada**, use uma destas opções:

**Opção A (mais simples):**
```powershell
cd "C:\Projetos DEV\Evolução de Skills e MCP - Claude Code e Cursor"
.\setup.cmd
.\verify.cmd
```

**Opção B (PowerShell Bypass):**
```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\setup-dev.ps1
powershell -ExecutionPolicy Bypass -File .\scripts\verify-local.ps1
```

**Opção C (liberar só para seu usuário, permanente):**
```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```
Depois `.\setup.ps1` e `.\verify.ps1` funcionam normalmente.

---

## Passo 7 — Docker (opcional, depois dos testes)

1. Instale [Docker Desktop](https://www.docker.org/products/docker-desktop/)
2. Inicie o Docker Desktop e espere **Engine running**
3. Então:

```powershell
cd "C:\Projetos DEV\Evolução de Skills e MCP - Claude Code e Cursor\infra"
docker compose up -d --build
```

---

## Resumo dos erros que você viu

| Erro | Causa | Solução |
|------|-------|---------|
| `.\scripts\setup-dev.ps1` não encontrado | Terminal em `infra\` | `cd ..` e use `.\setup.ps1` |
| `pip não é reconhecido` | Python não instalado | Passos 1–5 acima |
| `dockerDesktopLinuxEngine` | Docker Desktop parado | Iniciar Docker Desktop |

---

## Depois que `.\verify.ps1` passar

Avise no chat: **"verify passou, pode consolidar no repo pai"** — aí executamos `consolidate-to-parent-repo.ps1 -Apply` com sua permissão no repo pai.
