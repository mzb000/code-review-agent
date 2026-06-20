import asyncio
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.table import Table

from ..agent.core import CodeReviewAgent, AgentConfig
from ..agent.reporters.console import ConsoleReporter
from ..agent.reporters.json_reporter import JSONReporter
from ..agent.reporters.html_reporter import HTMLReporter
from ..agent.reporters.sarif_reporter import SARIFReporter

cli = typer.Typer(help="AI Code Review Agent - Automated code review powered by LLM")
console = Console()


@cli.command()
def review(
    path: Path = typer.Argument(".", help="File or directory to review"),
    output: Optional[str] = typer.Option(None, "--output", "-o", help="Output format: console, json, html, sarif"),
    config: Optional[Path] = typer.Option(None, "--config", "-c", help="Config file path"),
    recursive: bool = typer.Option(True, "--recursive", "-r", help="Recursively review directories"),
):
    """Review a file or directory for code issues."""
    asyncio.run(_review_async(path, output, config, recursive))


async def _review_async(path: Path, output: Optional[str], config_path: Optional[Path], recursive: bool):
    agent_config = AgentConfig()
    if config_path:
        agent_config = _load_config(config_path)

    agent = CodeReviewAgent(agent_config)
    agent.register_reporter(ConsoleReporter())

    if output:
        if "json" in output:
            agent.register_reporter(JSONReporter())
        if "html" in output:
            agent.register_reporter(HTMLReporter())
        if "sarif" in output:
            agent.register_reporter(SARIFReporter())

    if path.is_file():
        result = await agent.review_file(path)
    elif path.is_dir():
        pattern = "**/*" if recursive else "*"
        result = await agent.review_directory(path, pattern)
    else:
        console.print(f"[red]Error: {path} not found[/red]")
        return

    console.print("[green]Review completed![/green]")


@cli.command()
def init():
    """Initialize AI Code Review Agent configuration."""
    config_path = Path("ai_code_review.yaml")
    if config_path.exists():
        console.print("[yellow]Config file already exists[/yellow]")
        return

    _generate_default_config(config_path)
    console.print(f"[green]Config file created: {config_path}[/green]")


@cli.command()
def version():
    """Show version information."""
    console.print("AI Code Review Agent v1.0.0")


def _load_config(path: Path) -> AgentConfig:
    import yaml
    with open(path, "r") as f:
        data = yaml.safe_load(f)
    return AgentConfig(**data.get("agent", {}))


def _generate_default_config(path: Path):
    import yaml
    config = {
        "agent": {
            "llm": {"provider": "openai", "model": "gpt-4", "api_key": "${OPENAI_API_KEY}"},
            "review": {
                "max_line_length": 120,
                "ignore_patterns": ["*.min.*", "*.lock", "__pycache__", "node_modules"],
                "enable_auto_fix": False,
                "parallel_reviews": True,
                "max_concurrent_reviews": 5,
            },
            "report": {"formats": ["console", "html"], "output_dir": "data/reports"},
            "cache": {"enabled": True, "ttl_seconds": 3600},
            "debug": False,
            "log_level": "INFO",
        }
    }
    with open(path, "w") as f:
        yaml.dump(config, f, default_flow_style=False)


if __name__ == "__main__":
    cli()
