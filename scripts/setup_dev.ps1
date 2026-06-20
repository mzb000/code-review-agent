# AI Code Review Agent - Development Setup Script

Write-Host "Setting up AI Code Review Agent development environment..." -ForegroundColor Green

# Check Python version
$pythonVersion = python --version 2>&1
Write-Host "Python: $pythonVersion"

# Create virtual environment
if (-not (Test-Path ".venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv .venv
}

# Activate virtual environment
& ".venv\Scripts\Activate.ps1"

# Install with dev dependencies
Write-Host "Installing dependencies..." -ForegroundColor Yellow
pip install -e ".[dev]"

# Create data directories
@("data\cache", "data\logs", "data\reports") | ForEach-Object {
    New-Item -ItemType Directory -Path $_ -Force | Out-Null
}

# Copy .env.example if .env doesn't exist
if (-not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "Created .env file from .env.example - please add your API keys" -ForegroundColor Yellow
}

Write-Host "Setup complete!" -ForegroundColor Green
Write-Host "Run 'ai-code-review --help' to get started" -ForegroundColor Cyan
