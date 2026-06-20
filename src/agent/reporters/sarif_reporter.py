import json
from pathlib import Path
from ..core.context import ReviewContext
from .base import BaseReporter

SARIF_VERSION = "2.1.0"
SARIF_SCHEMA = "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Documents/Comprehensive-Example/sarif-2.1.0.json"


class SARIFReporter(BaseReporter):
    def __init__(self, output_dir: Path = Path("data/reports")):
        super().__init__("sarif")
        self.output_dir = output_dir

    async def report(self, results: dict, context: ReviewContext) -> Path:
        self.output_dir.mkdir(parents=True, exist_ok=True)

        sarif_log = {
            "$schema": SARIF_SCHEMA,
            "version": SARIF_VERSION,
            "runs": [{
                "tool": {
                    "driver": {
                        "name": "AI Code Review Agent",
                        "version": "1.0.0",
                        "informationUri": "https://github.com/ai-code-review-agent",
                        "rules": [],
                    }
                },
                "results": [],
                "artifacts": [],
            }],
        }

        rule_ids = set()
        for issue in context.issues:
            if issue.rule_id not in rule_ids:
                rule_ids.add(issue.rule_id)
                sarif_log["runs"][0]["tool"]["driver"]["rules"].append({
                    "id": issue.rule_id,
                    "shortDescription": {"text": issue.message},
                    "properties": {"category": issue.category},
                })

            sarif_log["runs"][0]["results"].append({
                "ruleId": issue.rule_id,
                "message": {"text": issue.message},
                "level": "error" if issue.severity in ("critical", "high") else "warning",
                "locations": [{
                    "physicalLocation": {
                        "artifactLocation": {
                            "uri": str(context.file_path) if context.file_path else "unknown",
                        },
                        "region": {
                            "startLine": issue.line,
                            "startColumn": issue.column or 1,
                        },
                    }
                }],
            })

        if context.file_path:
            sarif_log["runs"][0]["artifacts"].append({
                "location": {"uri": str(context.file_path)},
                "length": len(context.code),
            })

        filename = f"review_{context.timestamp.strftime('%Y%m%d_%H%M%S')}.sarif"
        filepath = self.output_dir / filename
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(sarif_log, f, indent=2)

        return filepath
