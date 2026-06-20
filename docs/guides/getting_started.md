# Getting Started with AI Code Review Agent

## Installation

```bash
pip install ai-code-review-agent

# Or from source
git clone https://github.com/your-repo/ai-code-review-agent.git
cd ai-code-review-agent
pip install -e .
```

## Configuration

1. Copy `.env.example` to `.env` and add your API keys
2. Run `ai-code-review init` to create default config
3. Edit `ai_code_review.yaml` as needed

## Usage

### CLI

```bash
# Review a single file
ai-code-review review path/to/file.py

# Review entire directory
ai-code-review review ./src --output html,json

# Initialize configuration
ai-code-review init
```

### API

```bash
# Start API server
uvicorn src.api.app:create_app --port 8000

# Submit code for review
curl -X POST http://localhost:8000/api/review \
  -H "Content-Type: application/json" \
  -d '{"code": "print(1)", "language": "python"}'
```

### Docker

```bash
docker-compose up -d
```
