param(
    [ValidateSet("codex", "claude", "all")]
    [string]$Target = "codex"
)

$ErrorActionPreference = "Stop"

$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillNames = @(
    "company",
    "japanese-es-writing",
    "nature-polishing",
    "nature-writing"
)
$AgentFiles = @(
    "es-researcher.md",
    "es-writer.md",
    "es-reviewer.md"
)

function Install-SkillsTo([string]$SkillsRoot) {
    New-Item -ItemType Directory -Force -Path $SkillsRoot | Out-Null
    foreach ($SkillName in $SkillNames) {
        $Source = Join-Path $ProjectRoot "skills\$SkillName"
        $Dest = Join-Path $SkillsRoot $SkillName
        if (-not (Test-Path $Source)) {
            throw "Skill source not found: $Source"
        }
        if (Test-Path $Dest) {
            Remove-Item -LiteralPath $Dest -Recurse -Force
        }
        Copy-Item -Path $Source -Destination $Dest -Recurse
        Write-Host "Installed skill $SkillName to $Dest"
    }
}

function Install-AgentsTo([string]$AgentsRoot) {
    New-Item -ItemType Directory -Force -Path $AgentsRoot | Out-Null
    foreach ($AgentFile in $AgentFiles) {
        $Source = Join-Path $ProjectRoot ".claude\agents\$AgentFile"
        $Dest = Join-Path $AgentsRoot $AgentFile
        if (-not (Test-Path $Source)) {
            throw "Agent source not found: $Source"
        }
        Copy-Item -LiteralPath $Source -Destination $Dest -Force
        Write-Host "Installed agent $AgentFile to $Dest"
    }
}

if ($Target -eq "codex" -or $Target -eq "all") {
    $CodexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME ".codex" }
    Install-SkillsTo (Join-Path $CodexHome "skills")
}

if ($Target -eq "claude" -or $Target -eq "all") {
    $ClaudeHome = if ($env:CLAUDE_HOME) { $env:CLAUDE_HOME } else { Join-Path $HOME ".claude" }
    Install-SkillsTo (Join-Path $ClaudeHome "skills")
    Install-AgentsTo (Join-Path $ClaudeHome "agents")
}

Write-Host "Done. Restart your agent session to load the updated skills/agents."
