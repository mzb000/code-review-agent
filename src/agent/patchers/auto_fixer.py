from pathlib import Path
from typing import List, Optional
from ..core.context import ReviewContext, ReviewIssue


class AutoFixer:
    def __init__(self, backup: bool = True):
        self.backup = backup

    async def fix_issue(self, file_path: Path, issue: ReviewIssue) -> bool:
        if self.backup:
            backup_path = file_path.with_suffix(file_path.suffix + ".bak")
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            with open(backup_path, "w", encoding="utf-8") as f:
                f.write(content)

        return False

    async def fix_all(self, context: ReviewContext) -> List[ReviewIssue]:
        fixed = []
        for issue in context.issues:
            if issue.suggestion and context.file_path:
                success = await self.fix_issue(context.file_path, issue)
                if success:
                    fixed.append(issue)
        return fixed
