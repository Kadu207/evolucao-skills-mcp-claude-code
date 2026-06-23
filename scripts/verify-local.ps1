# Verifica API + workers sem Docker (pytest)

$ErrorActionPreference = "Stop"
$Root = Split-Path $PSScriptRoot -Parent
$python = Join-Path $Root ".venv\Scripts\python.exe"

if (-not (Test-Path $python)) {
    Write-Host "Venv nao encontrado. Rode primeiro: setup.cmd ou setup.ps1"
    exit 1
}

Set-Location $Root
& $python -m pytest tests -v
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host ""
Write-Host "Workers registrados:"
& $python -c "from workers._base.registry import list_workers; import json; print(json.dumps(list_workers(), indent=2))"

Write-Host ""
Write-Host "OK - testes passaram. Para Docker:"
Write-Host "  cd infra"
Write-Host "  docker compose up -d --build"
