param(
  [Parameter(Mandatory = $true)]
  [string]$FeatureId,
  [string]$FeatureName = "nova-feature"
)

$root = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
$dest = Join-Path $root ".specify\features\$FeatureId"
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Copy-Item (Join-Path $root ".specify\templates\spec-template.md") (Join-Path $dest "spec.md")
Write-Host "Feature scaffold: $dest"
