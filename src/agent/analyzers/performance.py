import re
from ..core.context import ReviewContext, ReviewIssue
from .base import BaseAnalyzer


PERFORMANCE_PATTERNS = {
    "python": [
        (r"for\s+\w+\s+in\s+range\(len\(", "Use enumerate() instead of range(len())", "PERF-001"),
        (r"\.append\(.*\)\s*\n\s+\w+\.append\(", "Consider using list comprehension instead of multiple appends", "PERF-002"),
        (r"pd\.DataFrame\.append", "DataFrame.append is deprecated, use pd.concat", "PERF-003"),
        (r"while\s+True", "Potential infinite loop - ensure break condition exists", "PERF-004"),
    ],
    "javascript": [
        (r"for\s*\(\s*let\s+\w+\s*=\s*0\s*;\s*\w+\s*<\s*\w+\.length\s*;\s*\w+\+\+\s*\)",
         "Consider using forEach, map, or for...of instead of C-style for loop", "PERF-001"),
        (r"\.innerHTML\s*\+?=", "Direct innerHTML assignment can be slow, use textContent or DOM methods", "PERF-002"),
    ],
}


class PerformanceAnalyzer(BaseAnalyzer):
    def __init__(self):
        super().__init__()
        self.name = "performance"

    async def analyze(self, context: ReviewContext) -> dict:
        issues = []
        lines = context.code.split("\n")
        lang_patterns = PERFORMANCE_PATTERNS.get(context.language, [])

        for i, line in enumerate(lines, 1):
            for pattern, msg, rule_id in lang_patterns:
                if re.search(pattern, line):
                    issues.append(ReviewIssue(
                        line=i, column=1, severity="medium",
                        message=msg, rule_id=rule_id, category="performance"
                    ))

        for issue in issues:
            context.add_issue(issue)

        return {
            "analyzer": self.name,
            "issues_count": len(issues),
            "issues": issues,
            "score": max(0, 100 - len(issues) * 10),
        }

    def supports_language(self, language: str) -> bool:
        return language in PERFORMANCE_PATTERNS
