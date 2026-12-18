<#
.SYNOPSIS
PowerShell runner for standalone skill repository pro-habit-design-friction-engineering.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pro-habit-design-friction-engineering'
)

$ErrorActionPreference = 'Stop'
$SkillId = '486'
$SkillSlug = 'pro-habit-design-friction-engineering'
$RepoUrl = 'https://github.com/vbc-official/pro-habit-design-friction-engineering.git'

$RequiredInputs = @(
    @{ Field = 'Target Habits (Build or Break)'; Detail = '1-2 habits to build and/or 1-2 unwanted habits to reduce or eliminate.' },
    @{ Field = 'Current Daily Anchors'; Detail = 'Reliable existing routines (waking up, making coffee, closing laptop, brushing teeth).' },
    @{ Field = 'Environment & Failure Triggers'; Detail = 'Where and when the habit happens, plus what usually derails consistency.' },
    @{ Field = 'Minimum Viable Time'; Detail = 'Realistic daily time available even on chaotic days.' }
)
$Checklist = @(
    'Habit Design Blueprint specifying Cue, Stack, 2-Minute Version, and Full Version.',
    'Physical and digital Friction Engineering checklist.',
    '30-day visual habit tracker with Never-Miss-Twice recovery protocol.',
    'Troubleshooting guide for travel and high-stress weeks.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Building Sticky Habits via Cue Design and Friction Engineering'
            Category = 'Career, Productivity & Creator'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
