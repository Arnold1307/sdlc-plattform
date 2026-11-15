[CmdletBinding()]
param(
    [string]$ComposeEnvFile = (Join-Path $PSScriptRoot '..\golden-path\.env')
)

$ErrorActionPreference = 'Stop'
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$workspaceRoot = Split-Path -Parent $repoRoot
$composeFile = Join-Path $repoRoot 'golden-path\compose.yml'
$composeDir = Split-Path -Parent $composeFile
$envPath = (Resolve-Path $ComposeEnvFile).Path

if (-not (Get-Command docker -ErrorAction SilentlyContinue)) {
    throw 'Docker CLI is not installed or not on PATH.'
}

& docker info --format '{{.ServerVersion}}' *> $null
if ($LASTEXITCODE -ne 0) {
    throw 'Docker daemon is not reachable; staging preflight stopped before any change.'
}

$requiredBuildContexts = @(
    (Join-Path $workspaceRoot 'SpecLab\backend'),
    (Join-Path $workspaceRoot 'ACTOR\backend'),
    (Join-Path $workspaceRoot 'openwiki\hub')
)
foreach ($context in $requiredBuildContexts) {
    if (-not (Test-Path -LiteralPath $context -PathType Container)) {
        throw "Required Compose build context is missing: $context"
    }
}

Push-Location $composeDir
try {
    & docker compose --env-file $envPath -f $composeFile config -q
    if ($LASTEXITCODE -ne 0) {
        throw 'Compose configuration validation failed.'
    }
}
finally {
    Pop-Location
}

Write-Output 'Staging preflight passed: Docker daemon, local Compose configuration, and build contexts are available.'
Write-Output 'Target: http://localhost:8081 (local staging only). No deployment or rollback was run.'
