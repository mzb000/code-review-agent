from ..core.context import ReviewContext
from .base import BaseReporter


class ConsoleReporter(BaseReporter):
    def __init__(self):
        super().__init__("console")

    async def report(self, results: dict, context: ReviewContext) -> None:
        import json

        file_info = context.file_path or "unknown"
        print(f"\n{'='*60}")
        print(f"  Code Review Report: {file_info}")
        print(f"  Language: {context.language}")
        print(f"  Timestamp: {context.timestamp}")
        print(f"{'='*60}")

        total_issues = 0
        for analyzer_name, result in results.items():
            if isinstance(result, dict) and "issues" in result:
                issues = result.get("issues", [])
                score = result.get("score", 0)
                total_issues += len(issues)
                print(f"\n  [{analyzer_name}] Score: {score}/100")
                for issue in issues[:5]:
                    print(f"    {issue.severity.upper():8} | Ln {issue.line} | {issue.message}")
                if len(issues) > 5:
                    print(f"    ... and {len(issues) - 5} more issues")

        if "ai_review" in results:
            print(f"\n  [AI Review]\n{results['ai_review'].get('review', 'No AI review')}")

        print(f"\n  Total Issues: {total_issues}")
        print(f"{'='*60}\n")
