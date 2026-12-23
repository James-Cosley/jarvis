Write-Host "Reverting last commit and pushing rollback to Render..." -ForegroundColor Yellow
git revert --no-edit HEAD
git push
Write-Host "Rollback pushed! Render is redeploying the previous version." -ForegroundColor Green
