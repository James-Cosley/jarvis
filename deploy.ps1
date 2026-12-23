param(
    [string]$Message = "Update J.A.R.V.I.S."
)

$ErrorActionPreference = "Stop"
$target = "AI\jarvis_website.py"

Write-Host "`n[1/5] Checking Python syntax..." -ForegroundColor Cyan
python -m py_compile $target
if ($LASTEXITCODE -ne 0) {
    Write-Host "Syntax error detected! Aborting push." -ForegroundColor Red
    exit 1
}

Write-Host "[2/5] Scanning for hardcoded API keys..." -ForegroundColor Cyan
$leaks = Select-String -Path $target -Pattern "AIzaSy[A-Za-z0-9_-]{10,}|AQ\.Ab[A-Za-z0-9_-]{10,}"
if ($leaks) {
    Write-Host "BLOCKED: Possible hardcoded API key found!" -ForegroundColor Red
    $leaks | ForEach-Object { Write-Host "  Line $($_.LineNumber): $($_.Line.Trim())" -ForegroundColor Yellow }
    exit 1
}

Write-Host "[3/5] Rotating old .bak files into backups/..." -ForegroundColor Cyan
New-Item -ItemType Directory -Force -Path "backups" | Out-Null
Get-ChildItem -Path "AI" -Filter "*.bak*" -ErrorAction SilentlyContinue | Move-Item -Destination "backups\" -Force
$baks = Get-ChildItem -Path "backups" -Filter "*.bak*" | Sort-Object LastWriteTime -Descending
if ($baks.Count -gt 3) {
    $baks | Select-Object -Skip 3 | Remove-Item -Force
}

Write-Host "[4/5] Staging and committing..." -ForegroundColor Cyan
git add -A
$status = git status --porcelain
if (-not $status) {
    Write-Host "No changes to commit." -ForegroundColor Yellow
    exit 0
}
git commit -m "$Message"

Write-Host "[5/5] Pushing to GitHub (triggers Render deploy)..." -ForegroundColor Cyan
git push
Write-Host "`nDone! Render is now redeploying." -ForegroundColor Green
