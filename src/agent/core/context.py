from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
from pathlib import Path
from datetime import datetime


@dataclass
class ReviewIssue:
    line: int
    column: Optional[int]
    severity: str
    message: str
    rule_id: str
    suggestion: Optional[str] = None
    category: str = "general"


@dataclass
class ReviewContext:
    file_path: Optional[Path] = None
    code: str = ""
    language: str = "unknown"
    issues: List[ReviewIssue] = field(default_factory=list)
    metrics: Dict[str, Any] = field(default_factory=dict)
    metadata: Dict[str, Any] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=datetime.utcnow)
    repository: Optional[str] = None
    branch: Optional[str] = None
    commit_hash: Optional[str] = None
    author: Optional[str] = None

    def add_issue(self, issue: ReviewIssue) -> None:
        self.issues.append(issue)

    def add_metric(self, key: str, value: Any) -> None:
        self.metrics[key] = value

    def reset(self) -> None:
        self.file_path = None
        self.code = ""
        self.language = "unknown"
        self.issues = []
        self.metrics = {}
        self.metadata = {}
        self.timestamp = datetime.utcnow()
