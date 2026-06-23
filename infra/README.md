# Scripts ficam na raiz do projeto

Os comandos `setup-dev.ps1` e `verify-local.ps1` **não** estão nesta pasta.

Na raiz do projeto (`Evolução de Skills e MCP - Claude Code e Cursor`):

```powershell
cd ..
.\setup.ps1
.\verify.ps1
```

Ou:

```powershell
cd ..
.\scripts\setup-dev.ps1
.\scripts\verify-local.ps1
```

Docker (nesta pasta):

```powershell
docker compose up -d --build
```

Requer Docker Desktop em execução.
