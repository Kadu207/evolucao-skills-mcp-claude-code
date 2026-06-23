# Corrige nesting apps/apps, specs/specs, workers/workers apos consolidacao
param(
    [string]$ParentRoot = ""
)

$ErrorActionPreference = "Stop"

if ([string]::IsNullOrWhiteSpace($ParentRoot)) {
    $child = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
    $parentDir = Split-Path $child -Parent
    foreach ($dir in Get-ChildItem -LiteralPath $parentDir -Directory) {
        if ($dir.FullName -eq $child) { continue }
        $marker = Join-Path $dir.FullName ".cursor\skills\inova-orchestrator\SKILL.md"
        if (Test-Path -LiteralPath $marker) { $ParentRoot = $dir.FullName; break }
    }
}

if (-not $ParentRoot) { throw "Parent repo nao encontrado" }
$ParentRoot = (Resolve-Path -LiteralPath $ParentRoot).Path

function Flatten-Nested {
    param([string]$Base, [string]$NestedName)
    $nested = Join-Path $Base $NestedName
    if (-not (Test-Path -LiteralPath $nested)) { return }
    Get-ChildItem -LiteralPath $nested -Force | ForEach-Object {
        $dest = Join-Path $Base $_.Name
        if (Test-Path -LiteralPath $dest) {
            Write-Host "SKIP exists: $dest"
        } else {
            Move-Item -LiteralPath $_.FullName -Destination $dest
            Write-Host "Moved: $($_.Name) -> $Base"
        }
    }
    if ((Get-ChildItem -LiteralPath $nested -Force | Measure-Object).Count -eq 0) {
        Remove-Item -LiteralPath $nested -Force
        Write-Host "Removed empty: $nested"
    }
}

Flatten-Nested -Base (Join-Path $ParentRoot "apps") -NestedName "apps"
Flatten-Nested -Base (Join-Path $ParentRoot "specs") -NestedName "specs"
Flatten-Nested -Base (Join-Path $ParentRoot "workers") -NestedName "workers"

# Remove apps/api/api duplicado (manter arquivos no nivel correto)
$nestedApi = Join-Path $ParentRoot "apps\api\api"
if (Test-Path -LiteralPath $nestedApi) {
    Get-ChildItem -LiteralPath $nestedApi -Recurse -File | ForEach-Object {
        $rel = $_.FullName.Substring($nestedApi.Length).TrimStart('\')
        $dest = Join-Path (Join-Path $ParentRoot "apps\api") $rel
        if (-not (Test-Path -LiteralPath $dest)) {
            $dir = Split-Path $dest -Parent
            if (-not (Test-Path -LiteralPath $dir)) {
                New-Item -ItemType Directory -Force -Path $dir | Out-Null
            }
            Copy-Item -LiteralPath $_.FullName -Destination $dest -Force
        }
    }
    Remove-Item -LiteralPath $nestedApi -Recurse -Force
    Write-Host "Removed duplicate: apps\api\api"
}

Write-Host "Flatten concluido em $ParentRoot"
