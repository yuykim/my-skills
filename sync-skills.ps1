# my-skills의 모든 스킬(<category>/skills/<name>/SKILL.md)을
# ~/.claude/skills 와 ~/.agents/skills 에 junction으로 연결한다.
#
# 사용법:
#   powershell -ExecutionPolicy Bypass -File sync-skills.ps1          # 연결
#   powershell -ExecutionPolicy Bypass -File sync-skills.ps1 -DryRun  # 미리보기
#
# - 이미 올바른 junction이면 그대로 둔다.
# - 다른 곳을 가리키는 junction/symlink는 다시 만든다.
# - 같은 이름의 실제 폴더가 있으면 건드리지 않고 경고만 한다.
# - my-skills를 가리키지만 원본이 사라진 junction은 지운다.
# - skill-targets.json에서 스킬별 연결 대상(both/claude/codex/none)을 정한다.

param([switch]$DryRun)

$ErrorActionPreference = 'Stop'
$Root = $PSScriptRoot
$Targets = [ordered]@{
    claude = (Join-Path $env:USERPROFILE '.claude\skills')
    codex  = (Join-Path $env:USERPROFILE '.agents\skills')
}

# 스킬별 연결 대상 (skill-targets.json: both | claude | codex | none)
$targetCfg = Get-Content -LiteralPath (Join-Path $Root 'skill-targets.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$skillTarget = @{}
$targetCfg.skills.PSObject.Properties | ForEach-Object { $skillTarget[$_.Name] = $_.Value }
function Test-Wanted($name, $kind) {
    $t = if ($skillTarget.ContainsKey($name)) { $skillTarget[$name] } else { $targetCfg.default }
    if ($t -notin @('both', 'claude', 'codex', 'none')) { throw "skill-targets.json: $name 값이 잘못됨 ($t)" }
    return ($t -eq 'both' -or $t -eq $kind)
}

function Get-LinkTarget($path) {
    $item = Get-Item -LiteralPath $path -Force
    if (-not $item.LinkType) { return $null }
    $t = @($item.Target)[0]
    return ($t -replace '^\\\\\?\\', '').TrimEnd('\')
}

function Remove-Link($path) {
    # 링크만 지우고 원본은 건드리지 않는다.
    [System.IO.Directory]::Delete($path)
}

# 원본 스킬 수집
$skills = @{}
Get-ChildItem -LiteralPath $Root -Directory | ForEach-Object {
    $skillsDir = Join-Path $_.FullName 'skills'
    if (Test-Path -LiteralPath $skillsDir) {
        Get-ChildItem -LiteralPath $skillsDir -Directory | Where-Object {
            Test-Path -LiteralPath (Join-Path $_.FullName 'SKILL.md')
        } | ForEach-Object {
            if ($skills.ContainsKey($_.Name)) {
                Write-Warning "중복 스킬 이름: $($_.Name) ($($skills[$_.Name]) / $($_.FullName))"
            } else {
                $skills[$_.Name] = $_.FullName
            }
        }
    }
}

foreach ($kind in $Targets.Keys) {
    $target = $Targets[$kind]
    if (-not (Test-Path -LiteralPath $target)) {
        if (-not $DryRun) { New-Item -ItemType Directory -Force $target | Out-Null }
    }
    Write-Host "== $target ($kind)" -ForegroundColor Cyan

    foreach ($name in ($skills.Keys | Sort-Object)) {
        $src = $skills[$name]
        $dst = Join-Path $target $name
        if (-not (Test-Wanted $name $kind)) {
            # 대상이 아니면 my-skills를 가리키는 링크만 제거
            if (Test-Path -LiteralPath $dst) {
                $cur = Get-LinkTarget $dst
                if ($cur -and $cur.StartsWith($Root, [StringComparison]::OrdinalIgnoreCase)) {
                    Write-Host "  unlink $name"
                    if (-not $DryRun) { Remove-Link $dst }
                }
            }
            continue
        }
        if (Test-Path -LiteralPath $dst) {
            $cur = Get-LinkTarget $dst
            if ($null -eq $cur) {
                Write-Warning "$dst 는 실제 폴더라 건너뜀 (원본을 my-skills로 옮긴 뒤 다시 실행)"
                continue
            }
            if ($cur -ieq $src.TrimEnd('\')) { continue }
            Write-Host "  relink $name"
            if (-not $DryRun) { Remove-Link $dst }
        } else {
            Write-Host "  link   $name"
        }
        if (-not $DryRun) { New-Item -ItemType Junction -Path $dst -Target $src | Out-Null }
    }

    # my-skills를 가리키지만 원본이 없어진 링크 정리
    Get-ChildItem -LiteralPath $target -Directory -Force | ForEach-Object {
        $cur = Get-LinkTarget $_.FullName
        if ($cur -and $cur.StartsWith($Root, [StringComparison]::OrdinalIgnoreCase) -and -not (Test-Path -LiteralPath $cur)) {
            Write-Host "  remove stale $($_.Name)"
            if (-not $DryRun) { Remove-Link $_.FullName }
        }
    }
}

Write-Host "완료: 스킬 $($skills.Count)개" -ForegroundColor Green
