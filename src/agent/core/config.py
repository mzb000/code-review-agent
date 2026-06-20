from dataclasses import dataclass, field
from typing import Optional, List
from pathlib import Path


@dataclass
class LLMConfig:
    provider: str = "google"
    model: str = "gemini-2.0-flash"
    api_key: Optional[str] = None
    temperature: float = 0.3
    max_tokens: int = 4096
    timeout: int = 60
    retry_count: int = 3


@dataclass
class ReviewConfig:
    max_line_length: int = 120
    ignore_patterns: List[str] = field(default_factory=lambda: [
        "*.min.*", "*.lock", "package-lock.json", "yarn.lock",
        "*.pyc", "__pycache__", ".git", "node_modules", "venv", ".venv"
    ])
    severity_levels: List[str] = field(default_factory=lambda: [
        "critical", "high", "medium", "low", "info"
    ])
    enable_auto_fix: bool = False
    parallel_reviews: bool = True
    max_concurrent_reviews: int = 5


@dataclass
class ReportConfig:
    formats: List[str] = field(default_factory=lambda: ["console", "json"])
    output_dir: Path = Path("data/reports")
    include_suggestions: bool = True
    include_metrics: bool = True


@dataclass
class CacheConfig:
    enabled: bool = True
    ttl_seconds: int = 3600
    backend: str = "redis"
    redis_url: str = "redis://localhost:6379/0"


@dataclass
class IntegrationConfig:
    git_providers: List[str] = field(default_factory=lambda: ["github", "gitlab", "bitbucket"])
    ci_cd: List[str] = field(default_factory=lambda: ["jenkins", "github_actions"])
    notifications: List[str] = field(default_factory=lambda: ["slack", "discord", "email"])


@dataclass
class AgentConfig:
    llm: LLMConfig = field(default_factory=LLMConfig)
    review: ReviewConfig = field(default_factory=ReviewConfig)
    report: ReportConfig = field(default_factory=ReportConfig)
    cache: CacheConfig = field(default_factory=CacheConfig)
    integrations: IntegrationConfig = field(default_factory=IntegrationConfig)
    debug: bool = False
    log_level: str = "INFO"
    workspace: Path = Path(".")
