<#
.SYNOPSIS
PowerShell runner for standalone skill repository web-accessible-forms-validation.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/web-accessible-forms-validation'
)

$ErrorActionPreference = 'Stop'
$SkillId = '007'
$SkillSlug = 'web-accessible-forms-validation'
$RepoUrl = 'https://github.com/vbc-official/web-accessible-forms-validation.git'

$RequiredInputs = @(
    @{ Field = 'Form Fields & Rules'; Detail = 'Complete field list, types, cross-field dependencies, conditional visibility, and validation constraints.' },
    @{ Field = 'Form & Schema Stack'; Detail = 'Form library (e.g., React Hook Form, Formik, native) and schema validator (Zod, Valibot, Yup).' },
    @{ Field = 'Submission & Error Contract'; Detail = 'API/Server Action endpoint, optimistic vs. blocking behavior, and server validation error payload shape.' },
    @{ Field = 'Accessibility Target'; Detail = 'Target compliance level (WCAG 2.1/2.2 AA) and screen-reader/keyboard support requirements.' }
)
$Checklist = @(
    'Shared Zod/Valibot schema with cross-field validation and inferred TypeScript types.',
    'Reusable accessible FormField wrapper (`useId`, `aria-describedby`, `aria-invalid`).',
    'First-error focus management and server error mapping.',
    'Automated accessibility and keyboard submission test cases.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Accessible Complex Forms with Schema Validation'
            Category = 'Frontend & Web Engineering'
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
