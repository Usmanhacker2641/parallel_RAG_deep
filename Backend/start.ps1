# Backend Setup and Run Script

Write-Host "================================" -ForegroundColor Cyan
Write-Host "RAG Backend Setup & Startup" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan

# Check if .env exists
if (!(Test-Path ".env")) {
    Write-Host "`n[WARNING] .env file not found!" -ForegroundColor Yellow
    Write-Host "Creating .env from .env.example..." -ForegroundColor Yellow
    Copy-Item ".env.example" ".env"
    Write-Host "✓ Created .env file. Please update with your API keys!" -ForegroundColor Green
    Write-Host ""
}

# Create data directories
Write-Host "`nCreating data directories..." -ForegroundColor Cyan
New-Item -ItemType Directory -Force -Path "data/uploads" | Out-Null
New-Item -ItemType Directory -Force -Path "data/indexes" | Out-Null
New-Item -ItemType Directory -Force -Path "data/metadata" | Out-Null
Write-Host "✓ Data directories created" -ForegroundColor Green

# Check Python
Write-Host "`nChecking Python installation..." -ForegroundColor Cyan
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found! Please install Python 3.8+" -ForegroundColor Red
    exit 1
}

# Install dependencies
Write-Host "`nInstalling dependencies..." -ForegroundColor Cyan
Write-Host "This may take a few minutes..." -ForegroundColor Yellow
pip install -r requirements.txt --quiet
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ Dependencies installed" -ForegroundColor Green
} else {
    Write-Host "✗ Failed to install dependencies" -ForegroundColor Red
    exit 1
}

# Download spaCy model
Write-Host "`nDownloading spaCy language model..." -ForegroundColor Cyan
python -m spacy download en_core_web_sm --quiet
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ spaCy model downloaded" -ForegroundColor Green
} else {
    Write-Host "⚠ spaCy model download may have failed" -ForegroundColor Yellow
}

# Run connectivity test
Write-Host "`nRunning connectivity test..." -ForegroundColor Cyan
python test_connectivity.py
if ($LASTEXITCODE -ne 0) {
    Write-Host "`n✗ Connectivity test failed!" -ForegroundColor Red
    Write-Host "Please check the errors above and fix them before starting the server." -ForegroundColor Yellow
    exit 1
}

# Start server
Write-Host "`n================================" -ForegroundColor Cyan
Write-Host "Starting FastAPI server..." -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan
Write-Host "`nServer will be available at: http://localhost:8000" -ForegroundColor Green
Write-Host "API docs: http://localhost:8000/docs" -ForegroundColor Green
Write-Host "Health check: http://localhost:8000/api/v1/health" -ForegroundColor Green
Write-Host "`nPress Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
