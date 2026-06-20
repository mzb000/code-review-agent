# CLI Usage Examples

## Basic File Review

```bash
ai-code-review review app.py
```

## Directory Review with HTML Report

```bash
ai-code-review review ./src --output html --recursive
```

## Multiple Output Formats

```bash
ai-code-review review ./project --output json,html,sarif
```

## Custom Configuration

```bash
ai-code-review review ./src --config custom_config.yaml
```

## CI/CD Integration

```bash
# Review only changed files
git diff --name-only main | xargs ai-code-review review
```
