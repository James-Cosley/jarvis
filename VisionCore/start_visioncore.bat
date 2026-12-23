@echo off
cd /d "%~dp0"
echo Starting VisionCore on http://127.0.0.1:8091 ...
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -m uvicorn visioncore_website:app --host 127.0.0.1 --port 8091
) else if exist "..\.venv\Scripts\python.exe" (
    "..\.venv\Scripts\python.exe" -m uvicorn visioncore_website:app --host 127.0.0.1 --port 8091
) else (
    python -m uvicorn visioncore_website:app --host 127.0.0.1 --port 8091
)
pause
