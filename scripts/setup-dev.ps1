# Setup ambiente de desenvolvimento (Windows)

$ErrorActionPreference = "Stop"
$Root = Split-Path $PSScriptRoot -Parent

function Get-WorkingPython {
    foreach ($candidate in @("py -3.11", "py -3.12", "py", "python3")) {
        $parts = $candidate -split " "
        $exe = $parts[0]
        $args = @()
        if ($parts.Length -gt 1) { $args = $parts[1..($parts.Length - 1)] }
        if (-not (Get-Command $exe -ErrorAction SilentlyContinue)) { continue }
        try {
            $version = & $exe @args -c "import sys; print(sys.version_info[:2])" 2>$null
            if ($LASTEXITCODE -eq 0 -and $version) { return @{ Exe = $exe; Args = $args } }
        } catch { continue }
    }
    return $null
}

$pyInfo = Get-WorkingPython
if (-not $pyInfo) {
    Write-Host "ERRO: Python 3.11+ não encontrado ou alias da Microsoft Store ativo." -ForegroundColor Red
    Write-Host ""
    Write-Host "Corrija assim:"
    Write-Host "  1. Instale Python 3.11+ de https://www.python.org/downloads/"
    Write-Host "  2. Marque 'Add python.exe to PATH'"
    Write-Host "  3. Desative alias: Configurações > Apps > Aliases de execução > desligar python.exe e python3.exe"
    Write-Host "  4. Rode este script novamente"
    exit 1
}

$venvPath = Join-Path $Root ".venv"
$pyExe = $pyInfo.Exe
$pyArgs = $pyInfo.Args

Write-Host "Python OK. Criando venv em .venv ..."
& $pyExe @pyArgs -m venv $venvPath

$pip = Join-Path $venvPath "Scripts\pip.exe"
$python = Join-Path $venvPath "Scripts\python.exe"

if (-not (Test-Path $pip)) {
    throw "venv criado mas pip não encontrado em $pip"
}

& $pip install -r (Join-Path $Root "apps\api\requirements.txt")
Write-Host ""
Write-Host "Pronto. Próximo passo:"
Write-Host "  .\scripts\verify-local.ps1"
