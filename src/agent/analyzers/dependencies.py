import re
from ..core.context import ReviewContext, ReviewIssue
from .base import BaseAnalyzer


IMPORT_PATTERNS = {
    "python": r"^(?:import\s+(\S+)|from\s+(\S+)\s+import)",
    "javascript": r"^(?:import\s+.*?\s+from\s+['\"](\S+)['\"]|require\(['\"](\S+)['\"]\))",
    "typescript": r"^(?:import\s+.*?\s+from\s+['\"](\S+)['\"]|require\(['\"](\S+)['\"]\))",
    "java": r"^import\s+(\S+);",
    "go": r"^import\s+[\"](.+)[\"]",
    "rust": r"^use\s+(\S+);",
}


class DependencyAnalyzer(BaseAnalyzer):
    def __init__(self):
        super().__init__()
        self.name = "dependencies"

    async def analyze(self, context: ReviewContext) -> dict:
        issues = []
        imports = []
        lines = context.code.split("\n")
        pattern = IMPORT_PATTERNS.get(context.language)

        if pattern:
            for i, line in enumerate(lines, 1):
                match = re.search(pattern, line)
                if match:
                    pkg = next((g for g in match.groups() if g), "")
                    imports.append({"line": i, "package": pkg})

        duplicate_imports = {}
        for imp in imports:
            pkg = imp["package"]
            if pkg in duplicate_imports:
                duplicate_imports[pkg].append(imp["line"])
            else:
                duplicate_imports[pkg] = [imp["line"]]

        for pkg, lines_list in duplicate_imports.items():
            if len(lines_list) > 1:
                issues.append(ReviewIssue(
                    line=lines_list[0], column=1, severity="low",
                    message=f"Duplicate import '{pkg}' on lines {lines_list}",
                    rule_id="DEP-001", category="dependencies"
                ))

        context.add_metric("total_imports", len(imports))
        context.add_metric("unique_imports", len(duplicate_imports))

        for issue in issues:
            context.add_issue(issue)

        return {
            "analyzer": self.name,
            "issues_count": len(issues),
            "issues": issues,
            "imports": imports,
            "score": max(0, 100 - len(issues) * 5),
        }

    def supports_language(self, language: str) -> bool:
        return language in IMPORT_PATTERNS
