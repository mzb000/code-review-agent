import re
from ..core.context import ReviewContext, ReviewIssue
from .base import BaseAnalyzer


BEST_PRACTICE_RULES = {
    "python": [
        (r"except\s*:", "Bare except clause - specify exception type", "BP-001"),
        (r"except\s+Exception\s*:", "Avoid catching generic Exception", "BP-002"),
        (r"raise\s+Exception\(", "Raise specific exception types instead of generic Exception", "BP-003"),
        (r"from\s+\w+\s+import\s+\*", "Wildcard imports are discouraged", "BP-004"),
        (r"^\s*print\(", "Consider using logging instead of print()", "BP-005"),
        (r"open\(.*\)\s*$", "File opened without context manager (with statement)", "BP-006"),
        (r"global\s", "Global variables are discouraged", "BP-007"),
    ],
    "javascript": [
        (r"==\s", "Use === instead of ==", "BP-001"),
        (r"!=\s", "Use !== instead of !=", "BP-002"),
        (r"console\.log\(", "Consider removing console.log() in production code", "BP-003"),
        (r"document\.write\(", "Avoid document.write()", "BP-004"),
    ],
}


class BestPracticesAnalyzer(BaseAnalyzer):
    def __init__(self):
        super().__init__()
        self.name = "best_practices"

    async def analyze(self, context: ReviewContext) -> dict:
        issues = []
        lines = context.code.split("\n")
        rules = BEST_PRACTICE_RULES.get(context.language, BEST_PRACTICE_RULES.get("python", []))

        for i, line in enumerate(lines, 1):
            for pattern, msg, rule_id in rules:
                if re.search(pattern, line):
                    issues.append(ReviewIssue(
                        line=i, column=1, severity="medium",
                        message=msg, rule_id=rule_id, category="best_practice"
                    ))

        for issue in issues:
            context.add_issue(issue)

        return {
            "analyzer": self.name,
            "issues_count": len(issues),
            "issues": issues,
            "score": max(0, 100 - len(issues) * 8),
        }

    def supports_language(self, language: str) -> bool:
        return True
