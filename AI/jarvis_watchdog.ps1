$ErrorActionPreference = "SilentlyContinue"
$aiDir     = "C:\Users\jimco\.vscode\AI"
$pyExe     = "C:\Users\jimco\.vscode\.venv\Scripts\python.exe"
$serverPy  = Join-Path $aiDir "jarvis_website.py"
$ngrokUrl  = "hypnotist-dime-reaffirm.ngrok-free.dev"
$lockFile  = Join-Path $env:TEMP "jarvis_watchdog.lock"

# Prevent duplicate watchdog loops
if (Test-Path $lockFile) {
    $oldPid = Get-Content $lockFile -ErrorAction SilentlyContinue
    if ($oldPid -and (Get-Process -Id $oldPid -ErrorAction SilentlyContinue)) {
        exit 0
    }
}
Set-Content -Path $lockFile -Value $PID

while ($true) {
    # Ensure port 8090 server is listening
    $listening = Get-NetTCPConnection -LocalPort 8090 -State Listen -ErrorAction SilentlyContinue
    if (-not $listening -and (Test-Path $serverPy)) {
        Start-Process -FilePath $pyExe `
            -ArgumentList "`"$serverPy`"" `
            -WorkingDirectory $aiDir `
            -WindowStyle Hidden
        Start-Sleep -Seconds 3
    }

    # Ensure ngrok tunnel is running
    $ngrokRunning = Get-Process -Name "ngrok" -ErrorAction SilentlyContinue
    if (-not $ngrokRunning) {
        $ngrokCmd = Get-Command "ngrok.exe" -ErrorAction SilentlyContinue
        if (-not $ngrokCmd) {
            $candidates = @(
                "$env:LOCALAPPDATA\Microsoft\WinGet\Links\ngrok.exe",
                "$env:LOCALAPPDATA\ngrok\ngrok.exe",
                "C:\ngrok\ngrok.exe"
            )
            $found = $candidates | Where-Object { Test-Path $_ } | Select-Object -First 1
        } else {
            $found = $ngrokCmd.Source
        }
        if ($found) {
            Start-Process -FilePath $found `
                -ArgumentList "http --url=$ngrokUrl 8090" `
                -WorkingDirectory $aiDir `
                -WindowStyle Hidden
        }
    }

    Start-Sleep -Seconds 15
}
