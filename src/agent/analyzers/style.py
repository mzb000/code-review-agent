import re
from ..core.context import ReviewContext, ReviewIssue
from .base import BaseAnalyzer


STYLE_RULES = {
    "python": [
        (r"^\s{4}[^#\s]", "Use 4 spaces per indentation level", "STY-001"),
        (r"^\t+", "Use spaces instead of tabs", "STY-002"),
        (r"^import\s+(\w+\.)+\w+", "Avoid deep nested imports", "STY-003"),
        (r"(\s+)$", "Trailing whitespace detected", "STY-004"),
    ],
    "javascript": [
        (r"^\t+", "Use spaces instead of tabs (2 spaces recommended)", "STY-001"),
        (r"(\s+)$", "Trailing whitespace detected", "STY-002"),
        (r"var\s", "Use let or const instead of var", "STY-003"),
    ],
}


class StyleAnalyzer(BaseAnalyzer):
    def __init__(self):
        super().__init__()
        self.name = "style"

    async def analyze(self, context: ReviewContext) -> dict:
        issues = []
        lines = context.code.split("\n")

        for i, line in enumerate(lines, 1):
            rules = STYLE_RULES.get(context.language, STYLE_RULES.get("python", []))
            for pattern, msg, rule_id in rules:
                if re.search(pattern, line):
                    issues.append(ReviewIssue(
                        line=i, column=1, severity="low",
                        message=msg, rule_id=rule_id, category="style"
                    ))

        for issue in issues:
            context.add_issue(issue)

        return {
            "analyzer": self.name,
            "issues_count": len(issues),
            "issues": issues,
            "score": max(0, 100 - len(issues) * 3),
        }

    def supports_language(self, language: str) -> bool:
        return True
