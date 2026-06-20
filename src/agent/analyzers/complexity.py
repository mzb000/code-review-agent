import re
from ..core.context import ReviewContext, ReviewIssue
from .base import BaseAnalyzer


class ComplexityAnalyzer(BaseAnalyzer):
    def __init__(self):
        super().__init__()
        self.name = "complexity"

    async def analyze(self, context: ReviewContext) -> dict:
        issues = []
        lines = context.code.split("\n")
        total_lines = len(lines)
        blank_lines = sum(1 for l in lines if not l.strip())
        comment_lines = sum(1 for l in lines if l.strip().startswith(("#", "//", "/*", "*", "///")))
        code_lines = total_lines - blank_lines - comment_lines

        indent_levels = []
        for line in lines:
            stripped = line.rstrip()
            if stripped and not stripped.startswith(("#", "//", "/*", "*")):
                indent = len(line) - len(line.lstrip())
                indent_levels.append(indent)

        avg_indent = sum(indent_levels) / len(indent_levels) if indent_levels else 0
        max_indent = max(indent_levels) if indent_levels else 0

        if avg_indent > 8:
            issues.append(ReviewIssue(
                line=1, column=1, severity="medium",
                message=f"High average indentation depth ({avg_indent:.1f}) - consider refactoring",
                rule_id="CPX-001", category="complexity"
            ))

        context.add_metric("total_lines", total_lines)
        context.add_metric("code_lines", code_lines)
        context.add_metric("blank_lines", blank_lines)
        context.add_metric("comment_lines", comment_lines)
        context.add_metric("avg_indentation", round(avg_indent, 2))
        context.add_metric("max_indentation", max_indent)

        for issue in issues:
            context.add_issue(issue)

        return {
            "analyzer": self.name,
            "issues_count": len(issues),
            "issues": issues,
            "metrics": context.metrics,
            "score": max(0, 100 - len(issues) * 15),
        }

    def supports_language(self, language: str) -> bool:
        return True
