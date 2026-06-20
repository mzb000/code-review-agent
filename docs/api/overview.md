# API Overview

The AI Code Review Agent provides a REST API for code review services.

## Base URL

```
http://localhost:8000/api
```

## Endpoints

### Health Check
- `GET /health` - Check service status

### Code Review
- `POST /review` - Submit code for review
- `POST /review/file` - Upload a file for review

## Authentication

Optional API key authentication via Bearer token in the `Authorization` header.
