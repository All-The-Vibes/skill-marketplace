param(
    [string]$SyncTarget = (Join-Path (Split-Path -Parent (Split-Path -Parent $PSScriptRoot)) 'agent-marketplace-public'),
    [string]$SkillValidator = ''
)

$ErrorActionPreference = 'Stop'
$repoRoot = Split-Path -Parent $PSScriptRoot

Push-Location $repoRoot
try {
    $previousNoBytecode = $env:PYTHONDONTWRITEBYTECODE
    $env:PYTHONDONTWRITEBYTECODE = '1'
    python -m unittest tests.test_interactive_workflow_workbench tests.test_pr_review_workbench -v
    if ($LASTEXITCODE -ne 0) { throw 'Workbench tests failed.' }

    python -c "from pathlib import Path; compile(Path('skills/pr-review-workbench/scripts/pr_review_workbench.py').read_text(encoding='utf-8'), 'pr_review_workbench.py', 'exec')"
    if ($LASTEXITCODE -ne 0) { throw 'Python compilation failed.' }

    & (Join-Path $PSScriptRoot 'verify.ps1')

    if (-not $SkillValidator -and $env:CODEX_HOME) {
        $candidate = Join-Path $env:CODEX_HOME 'skills/.system/skill-creator/scripts/quick_validate.py'
        if (Test-Path -LiteralPath $candidate -PathType Leaf) { $SkillValidator = $candidate }
    }
    if (-not $SkillValidator -or -not (Test-Path -LiteralPath $SkillValidator -PathType Leaf)) {
        throw 'Codex skill validator not found. Pass -SkillValidator or set CODEX_HOME.'
    }
    foreach ($skill in @('interactive-workflow-workbench', 'pr-review-workbench')) {
        python $SkillValidator (Join-Path $repoRoot "skills/$skill")
        if ($LASTEXITCODE -ne 0) { throw "Codex validation failed for $skill." }
    }

    $secretPatterns = @(
        '-----BEGIN [A-Z ]*PRIVATE KEY-----',
        '(?i)\bhf_[a-z0-9]{12,}',
        '(?i)\b(ghp|github_pat)_[a-z0-9_]{12,}',
        '(?i)\b(api[_-]?key|access[_-]?token|secret)\s*[:=]\s*["''][^"'']{8,}'
    )
    $publicFiles = Get-ChildItem -LiteralPath (Join-Path $repoRoot 'skills') -Recurse -File
    foreach ($file in $publicFiles) {
        $content = Get-Content -Raw -LiteralPath $file.FullName
        foreach ($pattern in $secretPatterns) {
            if ($content -match $pattern) { throw "Public-safety scan hit in $($file.FullName)." }
        }
    }

    if (-not (Test-Path -LiteralPath $SyncTarget -PathType Container)) {
        throw "Sync target does not exist: $SyncTarget"
    }
    foreach ($skill in @('interactive-workflow-workbench', 'pr-review-workbench')) {
        $source = Join-Path $repoRoot "skills/$skill"
        $target = Join-Path $SyncTarget "skills/$skill"
        if (-not (Test-Path -LiteralPath $target -PathType Container)) {
            throw "Sync target is missing skill package: $target"
        }
        $sourceFiles = Get-ChildItem -LiteralPath $source -Recurse -File | Where-Object { $_.Extension -ne '.pyc' -and $_.FullName -notmatch '[\\/]__pycache__[\\/]' } | ForEach-Object { $_.FullName.Substring($source.Length).TrimStart('\', '/') } | Sort-Object
        $targetFiles = Get-ChildItem -LiteralPath $target -Recurse -File | Where-Object { $_.Extension -ne '.pyc' -and $_.FullName -notmatch '[\\/]__pycache__[\\/]' } | ForEach-Object { $_.FullName.Substring($target.Length).TrimStart('\', '/') } | Sort-Object
        if (($sourceFiles -join "`n") -ne ($targetFiles -join "`n")) {
            throw "Package file list differs for $skill."
        }
        foreach ($relative in $sourceFiles) {
            $sourceHash = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $source $relative)).Hash
            $targetHash = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $target $relative)).Hash
            if ($sourceHash -ne $targetHash) { throw "Package parity failed for $skill/$relative." }
        }
    }

    Write-Output 'Release check passed: tests, Codex validation, catalog, safety, and two-package parity.'
}
finally {
    $env:PYTHONDONTWRITEBYTECODE = $previousNoBytecode
    Pop-Location
}
