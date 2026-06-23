# Atalho — se .\verify.ps1 falhar por Execution Policy, use verify.cmd
powershell -NoProfile -ExecutionPolicy Bypass -File "$PSScriptRoot\scripts\verify-local.ps1" @args
