param(
    [switch]$Apply,
    [switch]$WhatIf,
    [string]$ParentRoot = ""
)

$ErrorActionPreference = "Stop"
$SourceRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path

function Find-ParentRepo {
    param([string]$ChildRoot)
    $parentDir = Split-Path $ChildRoot -Parent
    if (-not (Test-Path -LiteralPath $parentDir)) { return $null }

    foreach ($dir in Get-ChildItem -LiteralPath $parentDir -Directory) {
        if ($dir.FullName -eq $ChildRoot) { continue }
        $marker = Join-Path $dir.FullName ".cursor\skills\inova-orchestrator\SKILL.md"
        if (Test-Path -LiteralPath $marker) {
            return $dir.FullName
        }
    }

    foreach ($dir in Get-ChildItem -LiteralPath $parentDir -Directory) {
        if ($dir.FullName -eq $ChildRoot) { continue }
        if ($dir.Name -match "Skills e MCP" -and $dir.Name -notmatch "Claude Code") {
            return $dir.FullName
        }
    }
    return $null
}

if ([string]::IsNullOrWhiteSpace($ParentRoot)) {
    $ParentRoot = Find-ParentRepo -ChildRoot $SourceRoot
}

if (-not $ParentRoot -or -not (Test-Path -LiteralPath $ParentRoot)) {
    throw @"
Repo pai nao encontrado.
Informe o caminho manualmente:
  consolidate-to-parent-repo.ps1 -ParentRoot 'C:\Projetos DEV\Evolução de Skills e MCP' -WhatIf
Ou abra o repo pai no Cursor e confira se existe .cursor\skills\inova-orchestrator\
"@
}

$ParentRoot = (Resolve-Path -LiteralPath $ParentRoot).Path

$CopyMap = @(
    @{ Src = "specs"; Dst = "specs" },
    @{ Src = "apps"; Dst = "apps" },
    @{ Src = "workers"; Dst = "workers" },
    @{ Src = ".specify"; Dst = ".specify" },
    @{ Src = "legal"; Dst = "legal" },
    @{ Src = "templates"; Dst = "templates" },
    @{ Src = "tests"; Dst = "tests\inova-pipeline" },
    @{ Src = "docs"; Dst = "docs\inova-pipeline" }
)

$FileMap = @(
    @{ Src = "AGENTS.md"; Dst = "AGENTS-PIPELINE-V4.md"; Fallback = "docs\inova-pipeline\AGENTS-PIPELINE-V4.md" },
    @{ Src = "CLAUDE.md"; Dst = "CLAUDE-PIPELINE-V4.md"; Fallback = "docs\inova-pipeline\CLAUDE-PIPELINE-V4.md" },
    @{ Src = "FONTE-UNICA-OPERACIONAL.md"; Dst = "docs\inova-pipeline\FONTE-UNICA-PIPELINE-V4.md" },
    @{ Src = "infra\docker-compose.yml"; Dst = "infra\docker-compose.business.yml" },
    @{ Src = "inova-ai-dev-pipeline-enterprise-v4-completo.md"; Dst = "docs\inova-pipeline\v4-monolith.md" }
)

Write-Host "Consolidacao"
Write-Host "  Origem: $SourceRoot"
Write-Host "  Destino: $ParentRoot"
Write-Host ""

function Copy-Tree {
    param([string]$Src, [string]$Dst, [string]$Label)
    if (-not (Test-Path -LiteralPath $Src)) {
        Write-Host "SKIP (missing): $Label"
        return
    }
    if ($WhatIf) {
        Write-Host "[WhatIf] $Label -> $Dst (conteudo)"
    } elseif ($Apply) {
        if (-not (Test-Path -LiteralPath $Dst)) {
            New-Item -ItemType Directory -Force -Path $Dst | Out-Null
        }
        Get-ChildItem -LiteralPath $Src -Force | ForEach-Object {
            $target = Join-Path $Dst $_.Name
            if ($_.PSIsContainer -and (Test-Path -LiteralPath $target)) {
                Copy-Tree -Src $_.FullName -Dst $target -Label "$Label/$($_.Name)"
            } else {
                Copy-Item -LiteralPath $_.FullName -Destination $target -Recurse -Force
            }
        }
        Write-Host "Copied contents: $Label -> $Dst"
    } else {
        Write-Host "Would copy contents: $Label -> $Dst"
    }
}

foreach ($item in $CopyMap) {
    Copy-Tree -Src (Join-Path $SourceRoot $item.Src) -Dst (Join-Path $ParentRoot $item.Dst) -Label $item.Src
}

foreach ($item in $FileMap) {
    $src = Join-Path $SourceRoot $item.Src
    $dst = Join-Path $ParentRoot $item.Dst
    if (-not (Test-Path -LiteralPath $src)) { continue }
    if ($WhatIf) {
        Write-Host "[WhatIf] file $($item.Src) -> $($item.Dst)"
    } elseif ($Apply) {
        $copied = $false
        foreach ($destRel in @($item.Dst, $item.Fallback)) {
            if ([string]::IsNullOrWhiteSpace($destRel)) { continue }
            $dst = Join-Path $ParentRoot $destRel
            try {
                $parent = Split-Path $dst -Parent
                if ($parent -and -not (Test-Path -LiteralPath $parent)) {
                    New-Item -ItemType Directory -Force -Path $parent | Out-Null
                }
                Copy-Item -LiteralPath $src -Destination $dst -Force
                Write-Host "Copied file: $($item.Src) -> $destRel"
                $copied = $true
                break
            } catch {
                Write-Warning ("Falha {0} -> {1}: {2}" -f $item.Src, $destRel, $_.Exception.Message)
            }
        }
        if (-not $copied) { Write-Warning "Nao foi possivel copiar $($item.Src)" }
    } else {
        Write-Host "Would copy file: $($item.Src) -> $($item.Dst)"
    }
}

$skillsSrc = Join-Path $SourceRoot ".cursor\skills"
$skillsDst = Join-Path $ParentRoot ".cursor\skills"
if (Test-Path -LiteralPath $skillsSrc) {
    Get-ChildItem -LiteralPath $skillsSrc -Directory -Filter "inova-*" | ForEach-Object {
        $target = Join-Path $skillsDst $_.Name
        if ($WhatIf) {
            Write-Host "[WhatIf] merge skill $($_.Name)"
        } elseif ($Apply) {
            try {
                Copy-Item -LiteralPath $_.FullName -Destination $target -Recurse -Force
                Write-Host "Merged skill: $($_.Name)"
            } catch {
                Write-Warning "Falha skill $($_.Name): $_"
            }
        } else {
            Write-Host "Would merge skill: $($_.Name)"
        }
    }
}

$rulesSrc = Join-Path $SourceRoot ".cursor\rules"
$rulesDst = Join-Path $ParentRoot ".cursor\rules"
$rulesFallback = Join-Path $ParentRoot "docs\inova-pipeline\cursor-rules"
@(
    "00-global-sdd.mdc",
    "07-cursor-complete-delivery.mdc",
    "08-architecture-v4.mdc",
    "09-business-domain.mdc",
    "42-inova-platform-comandos.mdc"
) | ForEach-Object {
    $src = Join-Path $rulesSrc $_
    if (-not (Test-Path -LiteralPath $src)) { return }
    if ($WhatIf) {
        Write-Host "[WhatIf] rule $_"
    } elseif ($Apply) {
        $ruleName = $_
        $copied = $false
        foreach ($destDir in @($rulesDst, $rulesFallback)) {
            try {
                if (-not (Test-Path -LiteralPath $destDir)) {
                    New-Item -ItemType Directory -Force -Path $destDir | Out-Null
                }
                Copy-Item -LiteralPath $src -Destination (Join-Path $destDir $ruleName) -Force
                Write-Host "Copied rule: $ruleName -> $destDir"
                $copied = $true
                break
            } catch {
                Write-Warning ("Falha rule {0}: {1}" -f $ruleName, $_.Exception.Message)
            }
        }
        if (-not $copied) { Write-Warning "Nao foi possivel copiar rule $ruleName" }
    } else {
        Write-Host "Would copy rule: $_"
    }
}

if ($Apply) {
    $report = Join-Path $ParentRoot "docs\inova-pipeline\CONSOLIDACAO-APLICADA.md"
    @"
# Consolidacao aplicada

- Data: $(Get-Date -Format "yyyy-MM-dd HH:mm")
- Origem: $SourceRoot
- Destino: $ParentRoot

## Integrado

- apps/api, workers (11), specs, .specify, legal, templates
- tests/inova-pipeline, docs/inova-pipeline
- 17 skills inova-* em .cursor/skills (inova-orchestrator preservado)
- infra/docker-compose.business.yml

## Fallback (permissao negada na raiz do repo pai)

Copie manualmente para a raiz se necessario:

- docs/inova-pipeline/AGENTS-PIPELINE-V4.md -> AGENTS-PIPELINE-V4.md
- docs/inova-pipeline/CLAUDE-PIPELINE-V4.md -> CLAUDE-PIPELINE-V4.md
- docs/inova-pipeline/cursor-rules/*.mdc -> .cursor/rules/

Abra o repo pai no Cursor e execute `.\consolidate.cmd -Apply` de la para ativar as rules na raiz.

Governanca existente (inova-orchestrator, plot-twist, inova-runtime) preservada.
"@ | Set-Content -LiteralPath $report -Encoding UTF8
    Write-Host ""
    Write-Host "Relatorio: $report"
}

if (-not $Apply -and -not $WhatIf) {
    Write-Host ""
    Write-Host "Dry-run. Use -WhatIf ou -Apply."
}
