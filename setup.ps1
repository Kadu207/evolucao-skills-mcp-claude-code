# Atalho — se .\setup.ps1 falhar por Execution Policy, use setup.cmd ou:
# powershell -ExecutionPolicy Bypass -File .\scripts\setup-dev.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File "$PSScriptRoot\scripts\setup-dev.ps1" @args
