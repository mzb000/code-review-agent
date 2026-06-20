import json
from pathlib import Path
from ..core.context import ReviewContext
from .base import BaseReporter


class JSONReporter(BaseReporter):
    def __init__(self, output_dir: Path = Path("data/reports")):
        super().__init__("json")
        self.output_dir = output_dir

    async def report(self, results: dict, context: ReviewContext) -> Path:
        self.output_dir.mkdir(parents=True, exist_ok=True)

        report_data = {
            "file": str(context.file_path) if context.file_path else "unknown",
            "language": context.language,
            "timestamp": context.timestamp.isoformat(),
            "repository": context.repository,
            "branch": context.branch,
            "commit_hash": context.commit_hash,
            "author": context.author,
            "results": results,
            "metrics": context.metrics,
            "summary": {
                "total_issues": len(context.issues),
                "severity_counts": {},
            },
        }

        for issue in context.issues:
            sev = issue.severity
            report_data["summary"]["severity_counts"][sev] = \
                report_data["summary"]["severity_counts"].get(sev, 0) + 1

        filename = f"review_{context.timestamp.strftime('%Y%m%d_%H%M%S')}.json"
        filepath = self.output_dir / filename
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(report_data, f, indent=2, default=str)

        return filepath
