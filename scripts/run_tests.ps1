# Run all tests
Write-Host "Running AI Code Review Agent tests..." -ForegroundColor Cyan

# Unit tests
Write-Host "`nRunning unit tests..." -ForegroundColor Yellow
python -m pytest tests/unit -v
if ($LASTEXITCODE -ne 0) {
    Write-Host "Unit tests failed!" -ForegroundColor Red
    exit 1
}

# Integration tests
Write-Host "`nRunning integration tests..." -ForegroundColor Yellow
python -m pytest tests/integration -v
if ($LASTEXITCODE -ne 0) {
    Write-Host "Integration tests failed!" -ForegroundColor Red
    exit 1
}

# Lint check
Write-Host "`nRunning lint check..." -ForegroundColor Yellow
python -m ruff check src/
if ($LASTEXITCODE -ne 0) {
    Write-Host "Lint check failed!" -ForegroundColor Red
    exit 1
}

Write-Host "`nAll tests passed!" -ForegroundColor Green
