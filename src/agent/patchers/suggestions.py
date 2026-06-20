from typing import List, Optional
from ..core.context import ReviewIssue


class SuggestionEngine:
    def __init__(self):
        self.suggestion_templates = {
            "QC-001": "Consider breaking this line into multiple lines for better readability",
            "SEC-001": "Use environment variables or a secrets manager instead of hardcoding passwords",
            "SEC-002": "Store API keys in environment variables or a secure vault",
            "SEC-005": "Replace exec() with a safer alternative like subprocess.run()",
            "SEC-006": "Replace eval() with safe parsing libraries or JSON parsing",
            "BP-001": "Catch specific exceptions instead of using bare except",
            "BP-006": "Use 'with open(...) as f:' context manager pattern",
        }

    def get_suggestion(self, issue: ReviewIssue) -> Optional[str]:
        return self.suggestion_templates.get(issue.rule_id) or issue.suggestion

    def enhance_issues(self, issues: List[ReviewIssue]) -> List[ReviewIssue]:
        for issue in issues:
            suggestion = self.get_suggestion(issue)
            if suggestion:
                issue.suggestion = suggestion
        return issues
