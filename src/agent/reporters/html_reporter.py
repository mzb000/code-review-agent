from pathlib import Path
from ..core.context import ReviewContext
from .base import BaseReporter


HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Code Review Report - {filename}</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
               background: #f5f5f5; color: #333; padding: 20px; }}
        .container {{ max-width: 1200px; margin: 0 auto; }}
        .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                  color: white; padding: 30px; border-radius: 12px; margin-bottom: 24px; }}
        .header h1 {{ font-size: 1.8rem; margin-bottom: 8px; }}
        .header .meta {{ opacity: 0.85; font-size: 0.9rem; }}
        .summary-cards {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                         gap: 16px; margin-bottom: 24px; }}
        .card {{ background: white; padding: 20px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
        .card h3 {{ font-size: 0.85rem; text-transform: uppercase; color: #666; margin-bottom: 8px; }}
        .card .value {{ font-size: 2rem; font-weight: bold; }}
        .card .value.critical {{ color: #e53e3e; }}
        .card .value.high {{ color: #ed8936; }}
        .card .value.medium {{ color: #ecc94b; }}
        .section {{ background: white; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                   margin-bottom: 16px; overflow: hidden; }}
        .section-header {{ padding: 16px 20px; background: #fafafa; border-bottom: 1px solid #eee;
                          font-weight: 600; cursor: pointer; }}
        .section-body {{ padding: 16px 20px; }}
        table {{ width: 100%; border-collapse: collapse; }}
        th, td {{ padding: 10px 12px; text-align: left; border-bottom: 1px solid #eee; font-size: 0.9rem; }}
        th {{ background: #f8f8f8; font-weight: 600; }}
        .badge {{ display: inline-block; padding: 2px 8px; border-radius: 4px; font-size: 0.75rem;
                  font-weight: 600; text-transform: uppercase; }}
        .badge.critical {{ background: #fed7d7; color: #c53030; }}
        .badge.high {{ background: #feebc8; color: #c05621; }}
        .badge.medium {{ background: #fefcbf; color: #975a16; }}
        .badge.low {{ background: #e2e8f0; color: #4a5568; }}
        .badge.info {{ background: #bee3f8; color: #2b6cb0; }}
        .ai-review {{ white-space: pre-wrap; line-height: 1.6; }}
        @media (max-width: 768px) {{ .summary-cards {{ grid-template-columns: 1fr 1fr; }} }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Code Review Report</h1>
            <div class="meta">
                <p>File: {file_path} | Language: {language}</p>
                <p>Reviewed: {timestamp}</p>
            </div>
        </div>

        <div class="summary-cards">
            <div class="card">
                <h3>Total Issues</h3>
                <div class="value">{total_issues}</div>
            </div>
            {severity_cards}
        </div>

        {sections}

        {ai_review_section}
    </div>
</body>
</html>"""


class HTMLReporter(BaseReporter):
    def __init__(self, output_dir: Path = Path("data/reports")):
        super().__init__("html")
        self.output_dir = output_dir

    async def report(self, results: dict, context: ReviewContext) -> Path:
        self.output_dir.mkdir(parents=True, exist_ok=True)

        severity_counts = {}
        sections_html = ""
        ai_review_section = ""

        for analyzer_name, result in results.items():
            if isinstance(result, dict) and "issues" in result:
                issues = result.get("issues", [])
                score = result.get("score", 0)
                for issue in issues:
                    sev = issue.severity
                    severity_counts[sev] = severity_counts.get(sev, 0) + 1

                rows = ""
                for issue in issues:
                    rows += f"""<tr>
                        <td><span class="badge {issue.severity}">{issue.severity}</span></td>
                        <td>{issue.line}</td>
                        <td>{issue.rule_id}</td>
                        <td>{issue.message}</td>
                    </tr>"""

                sections_html += f"""<div class="section">
                    <div class="section-header">{analyzer_name} (Score: {score}/100)</div>
                    <div class="section-body">
                        <table><thead><tr><th>Severity</th><th>Line</th><th>Rule</th><th>Message</th></tr></thead>
                        <tbody>{rows or '<tr><td colspan="4">No issues found</td></tr>'}</tbody></table>
                    </div>
                </div>"""

        if "ai_review" in results:
            review_text = results["ai_review"].get("review", "No review available")
            ai_review_section = f"""<div class="section">
                <div class="section-header">AI Review</div>
                <div class="section-body"><div class="ai-review">{review_text}</div></div>
            </div>"""

        severity_cards = ""
        for sev, count in severity_counts.items():
            severity_cards += f"""<div class="card">
                <h3>{sev.title()}</h3>
                <div class="value {sev}">{count}</div>
            </div>"""

        html = HTML_TEMPLATE.format(
            filename=context.file_path.name if context.file_path else "unknown",
            file_path=context.file_path or "unknown",
            language=context.language,
            timestamp=context.timestamp.isoformat(),
            total_issues=len(context.issues),
            severity_cards=severity_cards,
            sections=sections_html,
            ai_review_section=ai_review_section,
        )

        filename = f"review_{context.timestamp.strftime('%Y%m%d_%H%M%S')}.html"
        filepath = self.output_dir / filename
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(html)

        return filepath
