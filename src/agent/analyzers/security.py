import re
from ..core.context import ReviewContext, ReviewIssue
from .base import BaseAnalyzer


SECURITY_PATTERNS = [
    (r"(?i)(password|passwd|pwd)\s*=\s*['\"].+['\"]", "Hardcoded password detected", "SEC-001", "critical"),
    (r"(?i)(api[_-]?key|apikey)\s*=\s*['\"].+['\"]", "Hardcoded API key detected", "SEC-002", "critical"),
    (r"(?i)(secret|token)\s*=\s*['\"].+['\"]", "Hardcoded secret/token detected", "SEC-003", "critical"),
    (r"(?i)(private_key|privatekey)\s*=\s*['\"]", "Hardcoded private key detected", "SEC-004", "critical"),
    (r"(?i)exec\s*\(", "Use of exec() - potential code injection risk", "SEC-005", "high"),
    (r"(?i)eval\s*\(", "Use of eval() - potential code injection risk", "SEC-006", "high"),
    (r"(?i)subprocess\.call\(.*shell=True", "Shell=True in subprocess - command injection risk", "SEC-007", "high"),
    (r"(?i)pickle\.loads?", "Insecure deserialization with pickle", "SEC-008", "high"),
    (r"(?i)sql_injection|SELECT.*FROM.*WHERE.*['\"]\+", "Potential SQL injection vulnerability", "SEC-009", "critical"),
    (r"(?i)(<!DOCTYPE|<!ENTITY|ENTITY\s+%)", "Possible XXE vulnerability", "SEC-010", "high"),
]


class SecurityAnalyzer(BaseAnalyzer):
    def __init__(self):
        super().__init__()
        self.name = "security"

    async def analyze(self, context: ReviewContext) -> dict:
        issues = []
        lines = context.code.split("\n")

        for i, line in enumerate(lines, 1):
            for pattern, msg, rule_id, severity in SECURITY_PATTERNS:
                if re.search(pattern, line):
                    issues.append(ReviewIssue(
                        line=i, column=1, severity=severity,
                        message=msg, rule_id=rule_id, category="security"
                    ))

        for issue in issues:
            context.add_issue(issue)

        return {
            "analyzer": self.name,
            "issues_count": len(issues),
            "issues": issues,
            "score": max(0, 100 - sum(
                30 if i.severity == "critical" else 20 if i.severity == "high" else 10
                for i in issues
            )),
        }

    def supports_language(self, language: str) -> bool:
        return True
