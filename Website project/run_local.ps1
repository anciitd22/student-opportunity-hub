Set-Location $PSScriptRoot

if (-not (Test-Path ".\.venv\Scripts\python.exe")) {
    Write-Host "Virtual environment not found at .\.venv\Scripts\python.exe" -ForegroundColor Red
    Write-Host "Create it first, then install requirements." -ForegroundColor Yellow
    exit 1
}

Write-Host "Starting Student Opportunity Hub on http://127.0.0.1:5000" -ForegroundColor Green
$env:FLASK_RUN_HOST = "127.0.0.1"
$env:FLASK_RUN_PORT = "5000"
$env:FLASK_DEBUG = "0"

& ".\.venv\Scripts\python.exe" "app.py"
