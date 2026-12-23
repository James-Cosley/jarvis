Get-NetTCPConnection -LocalPort 8090 -State Listen -ErrorAction SilentlyContinue |
    Where-Object { $_.OwningProcess -gt 0 } |
    ForEach-Object { Stop-Process -Id $_.OwningProcess -Force -ErrorAction SilentlyContinue }
Stop-Process -Name "ngrok" -Force -ErrorAction SilentlyContinue
Start-Sleep -Seconds 1

$ngrokPath = (Get-Command ngrok).Source

while ($true) {
    $portOpen = Get-NetTCPConnection -LocalPort 8090 -State Listen -ErrorAction SilentlyContinue
    if (-not $portOpen) {
        Start-Process -FilePath "C:\Users\jimco\.vscode\.venv\Scripts\pythonw.exe" `
                      -ArgumentList "C:\Users\jimco\.vscode\AI\jarvis_website.py" `
                      -WorkingDirectory "C:\Users\jimco\.vscode\AI" `
                      -RedirectStandardError "C:\Users\jimco\.vscode\AI\jarvis_web.log" `
                      -WindowStyle Hidden
        Start-Sleep -Seconds 3
    }

    $ngrokRunning = Get-Process -Name "ngrok" -ErrorAction SilentlyContinue
    if (-not $ngrokRunning) {
        Start-Process -FilePath $ngrokPath `
                      -ArgumentList "http --domain=hypnotist-dime-reaffirm.ngrok-free.dev 8090" `
                      -WindowStyle Hidden
    }

    Start-Sleep -Seconds 15
}