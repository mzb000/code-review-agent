# AI Code Review Agent

Advanced, automated code review agent powered by AI with multi-language support, security analysis, and intelligent suggestions.

## Features

- **Multi-Language Support**: Python, JavaScript, TypeScript, Java, Go, Rust, and more
- **7 Analysis Modules**: Code Quality, Security, Performance, Style, Best Practices, Complexity, Dependencies
- **AI-Powered Reviews**: LLM integration (OpenAI, Anthropic, Google) for intelligent feedback
- **Multiple Output Formats**: Console, JSON, HTML, SARIF
- **Git Integration**: Review changed files, PRs, and commits
- **CI/CD Ready**: GitHub Actions, Jenkins, Docker, Kubernetes
- **REST API**: FastAPI-based web service
- **Notifications**: Slack, Discord integration
- **Extensible**: Plugin system for custom analyzers

## Quick Start

```bash
pip install ai-code-review-agent

# Review a file
ai-code-review review myfile.py

# Review a directory with HTML report
ai-code-review review ./src --output html
```

## Documentation

- [Getting Started](docs/guides/getting_started.md)
- [API Overview](docs/api/overview.md)
- [Architecture](docs/architecture/system_design.md)

## License

MIT
