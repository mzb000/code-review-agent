# System Architecture

## Overview

The AI Code Review Agent follows a modular architecture with the following layers:

```
┌─────────────────────────────────────────────┐
│                   CLI / API                  │
├─────────────────────────────────────────────┤
│               Code Review Agent              │
├─────────┬─────────┬──────────┬──────────────┤
│Analyzers│  LLM    │ Reporters │  Patchers    │
├─────────┴─────────┴──────────┴──────────────┤
│              Integration Layer               │
│  Git │ GitHub │ GitLab │ Slack │ Discord     │
├─────────────────────────────────────────────┤
│        Storage Layer (Cache/DB/Logs)         │
└─────────────────────────────────────────────┘
```

## Components

### Code Review Agent
Orchestrates the review process by running analyzers, LLM review, and generating reports.

### Analyzers
Each analyzer checks for specific categories of issues:
- Code Quality, Security, Performance, Style, Best Practices, Complexity, Dependencies

### LLM Client
Integrates with OpenAI, Anthropic, or Google to provide AI-powered review insights.

### Reporters
Generate output in console, JSON, HTML, or SARIF format.

### Integrations
Connect with Git providers, CI/CD systems, and notification services.
