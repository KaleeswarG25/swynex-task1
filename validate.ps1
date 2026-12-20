param([string]$Input,[string]$Output,[string]$Label="RUN")
$validStage = @("received","processing","shipped","complete")
$validStatus = @("open","pending","closed")
try {
    $records = if ($Input -like "*.json") { Get-Content $Input -Raw | ConvertFrom-Json }
               else { Import-Csv $Input }
} catch { Write-Host "$Label: ERROR cannot read input: $_"; exit 1 }
if (-not $records -or $records.Count -eq 0) { Write-Host "$Label: ERROR input empty (0 records)"; exit 1 }
$flagCount = 0
foreach ($r in $records) {
    $f = @()
    if (-not $r.run_id)                        { $f += "missing_run_id" }
    if ($validStage -notcontains $r.stage)     { $f += "unknown_stage" }
    if ($validStatus -notcontains $r.status)   { $f += "unknown_status" }
    if ([string]::IsNullOrWhiteSpace($r.status)){ $f += "missing_status" }
    $d = 0; if ([int]::TryParse([string]$r.duration_seconds,[ref]$d)) {
        if ($d -lt 0) { $f += "negative_duration" }
    } else { $f += "invalid_duration" }
    $r | Add-Member -NotePropertyName validation_flags -NotePropertyValue $f -Force
    if ($f.Count -gt 0) { $flagCount++; Write-Host "$Label: FLAG $($r.run_id) -> $($f -join ', ')" }
}
$json = $records | ConvertTo-Json -Depth 6
$enc = New-Object System.Text.UTF8Encoding($false)
$absOut = if ([System.IO.Path]::IsPathRooted($Output)) { $Output } else { Join-Path (Get-Location).Path $Output }
[System.IO.File]::WriteAllText($absOut, $json, $enc)
Write-Host "$Label: $($records.Count) records validated, $flagCount flagged"
if ($flagCount -gt 0) { exit 2 } else { exit 0 }