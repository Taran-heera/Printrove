# WhatsApp Printrove Bot - Complete Startup Script
# This script starts both ngrok and the FastAPI server

$scriptPath = Split-Path -Parent -Path $MyInvocation.MyCommand.Definition
$rootPath = Split-Path -Parent -Path $scriptPath
$ngrokPath = Join-Path $rootPath "ngrok.exe"

# Configuration
$SERVER_PORT = 8000
$NGROK_TUNNEL = "http"

Write-Host "=" * 70 -ForegroundColor Cyan
Write-Host "🚀 WhatsApp Printrove Bot - Complete Startup" -ForegroundColor Cyan
Write-Host "=" * 70 -ForegroundColor Cyan

# Check if ngrok exists
if (-not (Test-Path $ngrokPath)) {
    Write-Host "`n❌ ngrok not found at: $ngrokPath" -ForegroundColor Red
    Write-Host "Please run setup_ngrok.ps1 first" -ForegroundColor Yellow
    exit 1
}

Write-Host "`n✅ ngrok executable found" -ForegroundColor Green

# Check Python
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "`n❌ Python not found or not in PATH" -ForegroundColor Red
    exit 1
}
Write-Host "✅ Python found: $pythonVersion" -ForegroundColor Green

# Check if port 8000 is in use
$portCheck = netstat -ano 2>$null | Select-String ":$SERVER_PORT "
if ($portCheck) {
    Write-Host "`n⚠️  Port $SERVER_PORT is already in use!" -ForegroundColor Yellow
    Write-Host "Killing previous Python processes..." -ForegroundColor Yellow
    Get-Process -Name python -ErrorAction SilentlyContinue | Stop-Process -Force
    Start-Sleep -Seconds 2
    Write-Host "✅ Cleaned up" -ForegroundColor Green
}

# Start ngrok in background
Write-Host "`n🌐 Starting ngrok tunnel..." -ForegroundColor Cyan
Start-Process -FilePath $ngrokPath -ArgumentList "$NGROK_TUNNEL", "$SERVER_PORT" -WindowStyle Hidden
Start-Sleep -Seconds 3

Write-Host "✅ ngrok tunnel started" -ForegroundColor Green
Write-Host "   URL: Check http://127.0.0.1:4040 for ngrok dashboard" -ForegroundColor Gray

# Start FastAPI server
Write-Host "`n🚀 Starting FastAPI server..." -ForegroundColor Cyan
Push-Location $scriptPath

Write-Host "`n" + "=" * 70
Write-Host "Server is starting... Please wait..." -ForegroundColor Yellow
Write-Host "=" * 70

python run_server.py

Pop-Location
Write-Host "`n✋ Startup script ended" -ForegroundColor Gray
