.PHONY: install dev test lint typecheck clean docker-build docker-up

install:
	pip install -e .

dev:
	pip install -e ".[dev]"

test:
	pytest tests/ -v --cov=src --cov-report=term-missing

lint:
	ruff check src/ tests/
	ruff format --check src/ tests/

typecheck:
	mypy src/

format:
	ruff format src/ tests/

clean:
	rm -rf build/ dist/ *.egg-info/ .pytest_cache/ .ruff_cache/
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete

docker-build:
	docker build -t ai-code-review-agent .

docker-up:
	docker-compose up -d

run-api:
	uvicorn src.api.app:create_app --host 0.0.0.0 --port 8000 --reload

run-cli:
	ai-code-review review $(path)

init:
	ai-code-review init

review:
	ai-code-review review $(path) --output html,json
