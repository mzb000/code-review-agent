import re
from ..core.context import ReviewContext, ReviewIssue
from .base import BaseAnalyzer


class CodeQualityAnalyzer(BaseAnalyzer):
    def __init__(self):
        super().__init__()
        self.name = "code_quality"

    async def analyze(self, context: ReviewContext) -> dict:
        issues = []
        lines = context.code.split("\n")

        for i, line in enumerate(lines, 1):
            if len(line.rstrip()) > 120:
                issues.append(ReviewIssue(
                    line=i, column=120, severity="low",
                    message=f"Line exceeds 120 characters ({len(line.rstrip())})",
                    rule_id="QC-001", category="readability"
                ))
            if line.strip().startswith("TODO"):
                issues.append(ReviewIssue(
                    line=i, column=1, severity="info",
                    message="TODO comment found - consider addressing or tracking it",
                    rule_id="QC-002", category="maintainability"
                ))
            if line.strip().startswith("FIXME"):
                issues.append(ReviewIssue(
                    line=i, column=1, severity="high",
                    message="FIXME comment found - requires immediate attention",
                    rule_id="QC-003", category="maintainability"
                ))
            if line.strip().startswith("XXX"):
                issues.append(ReviewIssue(
                    line=i, column=1, severity="medium",
                    message="XXX comment found - review needed",
                    rule_id="QC-004", category="maintainability"
                ))

        for issue in issues:
            context.add_issue(issue)

        return {
            "analyzer": self.name,
            "issues_count": len(issues),
            "issues": issues,
            "score": max(0, 100 - len(issues) * 5),
        }

    def supports_language(self, language: str) -> bool:
        return True
